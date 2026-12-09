#!/usr/bin/env python3
"""Simple multithreaded TCP connect port scanner (educational use).

Only scan systems you own or have explicit written permission to test.
"""
import argparse
import csv
import socket
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime


def scan_port(host, port, timeout):
    """Return (port, state, service) for one TCP port."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    service = "unknown"
                return port, "open", service
    except OSError:
        pass
    return port, "closed", ""


def main():
    p = argparse.ArgumentParser(description="Educational TCP port scanner")
    p.add_argument("host", help="Target host (use 127.0.0.1 or a machine you own)")
    p.add_argument("-s", "--start", type=int, default=1, help="First port")
    p.add_argument("-e", "--end", type=int, default=1024, help="Last port")
    p.add_argument("-t", "--threads", type=int, default=100, help="Worker threads")
    p.add_argument("--timeout", type=float, default=0.5, help="Seconds per port")
    p.add_argument("-o", "--output", default="scan_results.csv", help="CSV output file")
    args = p.parse_args()

    if not (1 <= args.start <= args.end <= 65535):
        p.error("Ports must satisfy 1 <= start <= end <= 65535")

    target = socket.gethostbyname(args.host)
    print(f"Scanning {args.host} ({target}) ports {args.start}-{args.end} ...")
    started = datetime.now()

    with ThreadPoolExecutor(max_workers=args.threads) as pool:
        results = list(pool.map(
            lambda port: scan_port(target, port, args.timeout),
            range(args.start, args.end + 1),
        ))

    open_ports = [r for r in results if r[1] == "open"]
    with open(args.output, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["host", "port", "state", "service"])
        for port, state, service in open_ports:
            w.writerow([target, port, state, service])

    for port, _, service in open_ports:
        print(f"  {port}/tcp open  {service}")
    print(f"Done in {datetime.now() - started}. {len(open_ports)} open port(s). Saved to {args.output}")


if __name__ == "__main__":
    main()
