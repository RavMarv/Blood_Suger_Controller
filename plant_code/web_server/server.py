import network
import config

# wifi parameters
SSID = "Patient"
PASSWORD = "very_secure"

measurements = []


async def start_access_point():
    ap = network.WLAN(network.WLAN.IF_AP)
    ap.active(True)
    ap.config(ssid=SSID, security=network.WLAN.SEC_WPA2, key=PASSWORD)
    ip = ap.ifconfig()[0]

    print("Wi-Fi: \"%s\"" % SSID)
    print("Wi-Fi password: \"%s\"" % PASSWORD)
    await serve(ip)


async def serve(ip):
    from microdot import Microdot, send_file

    app = Microdot()

    @app.get("/")
    @app.get("/index.html")
    async def homepage(request):
        return send_file("web_server/index.html", content_type="text/html; charset=utf-8")

    @app.get("/chart.umd.min.js")
    async def chart_library(request):
        return send_file("web_server/js/chart.umd.min.js", max_age=86400)

    @app.get("/plot.js")
    async def plot_script(request):
        return send_file("web_server/js/plot.js")

    @app.get("/measurements")
    async def get_measurements(request):
        return measurements

    print("Open http://%s/ on your PC" % ip)
    await app.start_server(host=ip, port=80)


def stop_access_point():
    network.WLAN(network.WLAN.IF_AP).active(False)


def add_measurement(time_min, glucose):
    measurements.append([time_min, glucose])
    if len(measurements) > config.HISTORY_SIZE:
        measurements.pop(0)
