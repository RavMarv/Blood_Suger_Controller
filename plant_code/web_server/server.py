import binascii
import gc
import network
import os


SSID = "Patient"
PASSWORD = "very_secure"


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

    print("Open http://%s/ on your PC" % ip)
    await app.start_server(host=ip, port=80)


def stop_access_point():
    network.WLAN(network.WLAN.IF_AP).active(False)


# TODO: Send each new sample to the browser when live plotting is added.
def add_measurement(time_min, glucose_mg_dl):
    return
