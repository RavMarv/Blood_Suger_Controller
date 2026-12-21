import asyncio
import math
import select
import sys

from web_server import server


def add_point(line):
    try:
        time_text, glucose_text = line.split()
        time_min = float(time_text)
        glucose = float(glucose_text)
        if not math.isfinite(time_min) or not math.isfinite(glucose):
            raise ValueError
    except ValueError:
        print("Enter two numbers, for example: 12.5 123.4")
        return

    server.add_measurement(time_min, glucose)
    print("Added:", time_min, "min,", glucose, "mg/dL")


async def read_terminal():
    # Poll instead of using input() so the web server can run while we type.
    keyboard = select.poll()
    keyboard.register(sys.stdin, select.POLLIN)
    line = ""
    print("Enter time and glucose, for example: 12.5 123.4")
    while True:
        while keyboard.poll(0):
            char = sys.stdin.read(1)
            if not char:
                return
            if char in ("\r", "\n"):
                if line:
                    print()
                    add_point(line)
                    line = ""
            elif char in ("\b", "\x7f"):
                if line:
                    line = line[:-1]
                    sys.stdout.write("\b \b")
            else:
                line += char
                sys.stdout.write(char)
        await asyncio.sleep_ms(20)


async def main():
    await asyncio.gather(server.start_access_point(), read_terminal())


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        server.stop_access_point()
