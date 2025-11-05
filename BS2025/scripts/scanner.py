#!/usr/bin/env python3
import subprocess
import sys

def scan_services(target):
    print(f"[+] Scanning services on {target}")
    try:
        result = subprocess.run(
            ['nmap', '-sV', '-p21,22,80,139,445', target],
            capture_output=True,
            text=True
        )
        print(result.stdout)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scanner.py <target_ip>")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    scan_services(target_ip)
