import asyncio
import time
from machine import ADC, Pin

import config
from web_server import server


def read_voltage(adc, calibrated):
    total = 0
    for _ in range(config.ADC_SAMPLES):
        # use read if calibration isnt avilable
        total += adc.read_uv() if calibrated else adc.read()
    average = total / config.ADC_SAMPLES
    if calibrated:
        return round(average / 1000000, 3)
    return round(average * config.ADC_FULL_SCALE_V / 4095, 3)


def insulin_rate(pin_voltage, reference_voltage):
    # subtracting matching ADC inputs cancels the networks common offset
    difference = (pin_voltage - reference_voltage) / config.NET_A
    return max(0, config.BASAL + config.K_U * difference)


def simulate_patient(insulin_mu_per_min, dt_minutes):
    # TODO
    return None


async def read_voltages():
    controllers = {}
    for name, pin in config.CONTROLLER_PINS.items():
        controllers[name] = ADC(Pin(pin), atten=ADC.ATTN_11DB)
    reference = ADC(Pin(config.REFERENCE_PIN), atten=ADC.ATTN_11DB)
    
    def has_adc_calibration(adc):
        try:
            adc.read_uv()
        except OSError as error:
            if error.args[0] != -258:
                raise
            print("ADC calibration unavailable. Using approximate voltages (read).")
            return False
        return True
    calibrated = has_adc_calibration(reference)
    server.adc_calibrated = calibrated

    previous = time.ticks_ms()
    elapsed_ms = 0
    while True:
        now = time.ticks_ms()
        dt_ms = time.ticks_diff(now, previous)
        elapsed_ms += dt_ms
        previous = now

        v_ref = read_voltage(reference, calibrated)
        volts = {}
        rates = {}
        for name, adc in controllers.items():
            volts[name] = read_voltage(adc, calibrated)
            rates[name] = insulin_rate(volts[name], v_ref)

        active_rate = rates[config.ACTIVE_CONTROLLER]
        dt_minutes = dt_ms / 1000 * config.TIME_SCALE
        glucose = simulate_patient(active_rate, dt_minutes)
        server.add_measurement(elapsed_ms / 1000, volts, v_ref, rates, glucose)
        await asyncio.sleep_ms(config.SAMPLE_MS)


async def main():
    await asyncio.gather(server.start_access_point(), read_voltages())


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        server.stop_access_point()
