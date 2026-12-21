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

## Terminal demo (`esp-test`)

This branch plots manual points instead of sampling the ADC pins. With the
program running, enter time in minutes and simulated glucose in mg/dL, separated
by a space. Press Enter after each pair:

```text
0 120
5.5 145.2
12.5 123.4
```

If you see `>>>`, you're at the Python prompt. For a direct USB terminal,
disconnect MicroPico, leave the board plugged in and run:

```powershell
python -m serial.tools.miniterm COM3 115200 --dtr 0 --rts 0
```

Replace `COM3` if needed. If the program is stopped, press **EN** and reconnect
to **Patient**. Wait for `Enter time and glucose` before typing. **Ctrl+]**
closes miniterm without stopping the demo.

Each valid pair prints `Added:`. The page reads `/measurements` once a second
and plots the latest `HISTORY_SIZE` pairs (default 100) in entry order.
Restarting clears the points. To restore ADC sampling, switch to `main` and
upload that project again.

The chart works offline. Upload both JavaScript files in `plant_code\web_server\js`
with the page. Edit `plot.js` for chart settings and live updates; `chart.umd.min.js`
is the bundled [Chart.js 4.6.3](https://www.chartjs.org/) library (MIT).

`plot.js` follows the [Chart.js line example](https://www.chartjs.org/docs/latest/samples/line/line.html).
`refresh()` passes the `[time, glucose]` pairs directly to Chart.js.