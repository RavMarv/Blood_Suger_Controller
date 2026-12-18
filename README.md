# Blood_Suger_Controller

Final project for introduction to control theory course

## ESP32 access point (MicroPython)

The ESP32 hosts its own Wi-Fi network and serves a local page using [Microdot](https://pypi.org/project/microdot/2.8.0/).

1. Open `Blood_Suger_Controller` in VS Code.

2. Connect MicroPico over USB. Use **MicroPico: Upload Project to Board**, then **MicroPico: Restart Board and Show Output**.

3. Join **ESP32-Demo** from your PC with the new password printed in the MicroPico terminal at startup. Note you will not have access to the internet.

4. Open the printed HTTP address (usually `http://192.168.4.1/`).


If needed, rebuild `plant_code\microdot.mpy` using `plant_code\lib\compile_microdot.py`.