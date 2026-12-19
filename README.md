# Blood_Suger_Controller

Final project for introduction to control theory course

## ESP32 access point (MicroPython)

The ESP32 hosts its own Wi-Fi network and serves a local page using [Microdot](https://pypi.org/project/microdot/2.8.0/).

1. Open `Blood_Suger_Controller` in VS Code.

2. Connect MicroPico over USB. Use **MicroPico: Upload Project to Board**, then
   **MicroPico: Restart Board and Show Output**.

3. Join **Patient** using the password printed at startup, then open the
   printed HTTP address (usually `http://192.168.4.1/`). No internet is expected.

If needed, rebuild `plant_code\microdot.mpy` using `plant_code\lib\compile_microdot.py`.

## One virtual patient, three controller commands

For coursework simulation only. Edit `plant_code\config.py`, upload the project
and restart to change the settings. No JavaScript edits are needed.

| Setting | Provisional value |
| --- | --- |
| `PATIENT`, `BASAL`, `TARGET` | `patient001`, 21.123 mU/min, 138.56 mg/dL |
| `ACTIVE_CONTROLLER` | `P` (or `PD`, `PID`) |
| `K_U`, `NET_A` | 15 mU/min per controller volt, 0.625 V/V |
| `TIME_SCALE` | 60 simulated minutes per real second |
| `SAMPLE_MS`, `ADC_SAMPLES`, `HISTORY_SIZE` | 1000 ms, 8 readings per pin, 100 rows |

The initial basal rate and glucose reference are the equilibrium values of
the `adult001` Bergman fit in `Plant\esp32\patients.py`. The patient name is
a display label, not a model loader. If you change patients, set both values.

1. **Voltage:** the ESP32 measures each controller and the buffered setpoint.
2. **Insulin:** each voltage gives a candidate simulated command. The dashed
   line is the configured basal rate, not a fourth controller.
3. **Glucose:** only `ACTIVE_CONTROLLER` feeds `simulate_patient()` in `main.py`.
   The function receives one rate in mU/min and the elapsed simulated minutes.
   It returns `None` for now, so only the target is plotted. Return glucose in
   mg/dL to populate the patient line. No patient dynamics or DAC drive run yet.

All charts use real elapsed seconds. The one-second sampling interval is for
display, not a closed-loop integration step. The target is a plot reference;
changing it does not drive the physical setpoint pin.

## ADC wiring and conversion

The defaults are GPIO34 (P), GPIO35 (PD), GPIO32 (PID) and GPIO33 (reference).
Use ADC1 pins in `CONTROLLER_PINS` and `REFERENCE_PIN` so Wi-Fi can stay active.
The board checks `read_uv()` once at startup for the shared ADC1 calibration.
Normally it averages eight microvolt readings and divides by 1,000,000.
If that check raises `ESP_ERR_INVALID_ARG` (-258), the board and dashboard
warn that voltages and derived commands are estimates. This mode uses
`average(read_u16()) * ADC_FULL_SCALE_V / 65535`. The nominal 3.3 V scale
is for testing the display, not a calibrated ESP32 conversion. Check against
known voltages before using readings for controller comparisons.
The chart shows volts **at the ESP32 pins**, not the original controller outputs.

Never connect a 5 V LM324 output directly to the ESP32. Use a separate network
for each input: 10 kOhm from the output to the pin, 20 kOhm from the pin to
common ground, 100 kOhm from the pin to 3V3 and 15 nF from the pin to ground.
Unconnected pins can give random readings. At 11 dB attenuation the approximate
linear range is 0.15 to 2.45 V on the classic ESP32.

Connect the buffered setpoint (V_sp) to GPIO33 through its own matching network.
Each network gives `V_pin = NET_A * V_output + offset`. Subtracting the
reference pin cancels the common offset. Dividing by `NET_A` recovers the
voltage difference before the networks:

```text
delta_V = (controller_pin_V - reference_pin_V) / NET_A
command_mU_per_min = max(0, BASAL + K_U * delta_V)
```

Equal pin voltages give basal. A higher controller voltage increases the command.
The same physical reference applies to all three channels.

The page reads `/measurements` every second. The response contains the display
settings and `rows` of `[seconds, P_V, PD_V, PID_V, reference_V, P_rate,
PD_rate, PID_rate, glucose]`. Restarting clears the history.

The chart works offline. Upload both JavaScript files in `plant_code\web_server\js`
with the page. Edit `plot.js` for chart settings and live updates; `chart.umd.min.js`
is the bundled [Chart.js 4.6.3](https://www.chartjs.org/) library (MIT).

`plot.js` follows the [Chart.js line example](https://www.chartjs.org/docs/latest/samples/line/line.html).
`makeChart()` sets up each chart and `refresh()` updates all three from one response.