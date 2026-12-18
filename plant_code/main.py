import asyncio

from web_server import server


async def main():
    # Start the future simulation here with asyncio.create_task(plant_loop()).
    await server.start_access_point()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    finally:
        server.stop_access_point()
