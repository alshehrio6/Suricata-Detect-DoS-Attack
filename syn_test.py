#!/usr/bin/env python3
"""
syn_test.py  -  Controlled SYN-flood traffic generator for an ISOLATED lab.

PURPOSE
    Generates TCP SYN traffic toward a target you own, so you can verify that
    your Suricata IDS raises the "Potential DOS" alert. This is a DETECTION
    test, not an attack tool.

SAFETY  (read the assignment's "Safety instructions" section)
    * Only run this inside a Host-only / isolated virtual network.
    * Only target a VM/IP that YOU own and control.
    * Never point it at the internet, a school network, or any third party.
      Doing so is illegal in most countries.
    * The script REQUIRES a duration and stops automatically when it ends.

REQUIREMENTS
    sudo apt install hping3      # on the Kali/attacker VM

USAGE
    sudo python3 syn_test.py --target 192.168.3.200 --port 80 --duration 10
    sudo python3 syn_test.py -t 192.168.3.200 -p 80 -d 10 --rate flood
"""

import argparse
import ipaddress
import shutil
import subprocess
import sys


def parse_args():
    p = argparse.ArgumentParser(
        description="Controlled SYN traffic generator for IDS testing (isolated lab only)."
    )
    p.add_argument("-t", "--target", required=True,
                   help="Target IP address (a VM you own, on the host-only network).")
    p.add_argument("-p", "--port", type=int, required=True,
                   help="Target TCP port (e.g. 80).")
    p.add_argument("-d", "--duration", type=int, required=True,
                   help="How many seconds to run. REQUIRED so the test always stops.")
    p.add_argument("--rate", choices=["flood", "fast", "faster"], default="fast",
                   help="Sending rate. 'flood' = as fast as possible (heaviest), "
                        "'faster' = ~medium, 'fast' = lighter. Default: fast.")
    return p.parse_args()


def validate(args):
    # Refuse anything that isn't a private/lab address, as a guard rail.
    try:
        ip = ipaddress.ip_address(args.target)
    except ValueError:
        sys.exit(f"[!] '{args.target}' is not a valid IP address.")
    if not (ip.is_private or ip.is_loopback):
        sys.exit("[!] Refusing to run: target is not a private/lab IP. "
                 "Only test VMs you own on an isolated network.")
    if not (1 <= args.port <= 65535):
        sys.exit("[!] Port must be between 1 and 65535.")
    if not (1 <= args.duration <= 120):
        sys.exit("[!] Duration must be between 1 and 120 seconds for a controlled test.")
    if shutil.which("hping3") is None:
        sys.exit("[!] hping3 not found. Install it with: sudo apt install hping3")


def confirm(args):
    print("=" * 60)
    print(" CONTROLLED SYN TEST  (isolated lab use only)")
    print(f"   Target   : {args.target}")
    print(f"   Port     : {args.port}")
    print(f"   Duration : {args.duration}s")
    print(f"   Rate     : {args.rate}")
    print("=" * 60)
    answer = input("Type 'yes' to confirm this is your own lab target: ").strip().lower()
    if answer != "yes":
        sys.exit("[*] Cancelled.")


def build_command(args):
    # -S = set SYN flag, -p = destination port, target last.
    cmd = ["hping3", "-S", "-p", str(args.port)]
    if args.rate == "flood":
        cmd.append("--flood")          # send as fast as possible, no replies shown
    elif args.rate == "faster":
        cmd.append("--faster")         # ~ every 1000 microseconds
    else:  # "fast"
        cmd.append("--fast")           # ~ 10 packets per second * bursts
    cmd.append(args.target)
    return cmd


def main():
    args = parse_args()
    validate(args)
    confirm(args)
    cmd = build_command(args)
    print(f"[*] Running: {' '.join(cmd)}")
    print(f"[*] Will stop automatically after {args.duration}s (or press Ctrl+C).")
    try:
        # 'timeout' guarantees the test ends even with --flood.
        subprocess.run(["timeout", str(args.duration)] + cmd, check=False)
    except KeyboardInterrupt:
        print("\n[*] Stopped early by user.")
    print("[*] Test finished. Check Suricata: sudo tail -n 50 /var/log/suricata/fast.log")


if __name__ == "__main__":
    main()
