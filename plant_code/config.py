# adult001 parameters
PATIENT = "adult001"
BASAL = 21.123 # mU/min (insulin)
TARGET = 138.56 # mg/dL (glucos)
ACTIVE_CONTROLLER = "P" # P, PD or PID
TIME_SCALE = 60 # simulated minutes per real second

# sampling
ADC_SAMPLES = 8
ADC_FULL_SCALE_V = 3.3  # Rough estimate for read_u16() only, not a calibration
SAMPLE_MS = 1000
HISTORY_SIZE = 100

# pin layout
CONTROLLER_PINS = {"P": 34, "PD": 35, "PID": 32}
REFERENCE_PIN = 33

# physical params
NET_A = 0.625 # ADC resistor network: V_pin_read = NET_A * V_controller_output + 0.20625 V
# TEMPORARY VALUE
K_U = 15 # mU/min per volt at the controller output


