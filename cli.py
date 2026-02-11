import argparse
import asyncio
import logging

log = logging.getLogger("stm32ctl")

async def send_cmd(host: str, port: int, cmd: str, timeout: float = 2.0) -> str:
    reader, writer = await asyncio.wait_for(asyncio.open_connection(host, port), timeout=timeout)
    try:
        writer.write((cmd.strip() + "\n").encode("utf-8"))
        await writer.drain()
        data = await asyncio.wait_for(reader.readline(), timeout=timeout)
        return data.decode("utf-8", errors="replace").strip()
    finally:
        writer.close()
        await writer.wait_closed()

async def async_main():
    p = argparse.ArgumentParser("stm32ctl")
    p.add_argument("--host", required=True)
    p.add_argument("--port", type=int, default=5000)
    p.add_argument("--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("ping")
    led = sub.add_parser("led")
    led.add_argument("state", choices=["on", "off"])
    args = p.parse_args()

    logging.basicConfig(level=getattr(logging, args.log_level), format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    cmd = "PING" if args.command == "ping" else f"LED {args.state.upper()}"
    log.debug("Sending command: %s to %s:%d", cmd, args.host, args.port)
    resp = await send_cmd(args.host, args.port, cmd)
    log.info("Response: %s", resp)
    print(resp)

def main():
    asyncio.run(async_main())

if __name__ == "__main__":
    main()