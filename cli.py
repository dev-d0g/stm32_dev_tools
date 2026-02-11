import argparse
import socket

def send_cmd(host: str, port: int, cmd: str, timeout: float = 2.0) -> str:
    data = (cmd.strip() + "\n").encode("utf-8")
    with socket.create_connection((host, port), timeout=timeout) as s:
        s.sendall(data)
        s.settimeout(timeout)
        resp = s.recv(1024)
    return resp.decode("utf-8", errors="replace").strip()

def main():
    p = argparse.ArgumentParser("stm32ctl")
    p.add_argument("--host", required=True, help="STM32 IP, e.g. 192.168.1.50")
    p.add_argument("--port", type=int, default=5000)

    sub = 