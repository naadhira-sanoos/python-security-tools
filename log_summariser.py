#!/usr/bin/env python3
"""Count failed SSH logins per source IP from a Linux auth log."""
import argparse
import csv
import re
from collections import Counter

PATTERN = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\d{1,3}(?:\.\d{1,3}){3})")


def main():
    p = argparse.ArgumentParser(description="Summarise failed SSH logins")
    p.add_argument("logfile", help="Path to auth log, e.g. /var/log/auth.log or sample_auth.log")
    p.add_argument("-o", "--output", default="failed_logins.csv")
    args = p.parse_args()

    by_ip, by_user = Counter(), Counter()
    with open(args.logfile, errors="ignore") as f:
        for line in f:
            m = PATTERN.search(line)
            if m:
                by_user[m.group(1)] += 1
                by_ip[m.group(2)] += 1

    with open(args.output, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source_ip", "failed_attempts"])
        w.writerows(by_ip.most_common())

    print("Top source IPs:")
    for ip, n in by_ip.most_common(10):
        print(f"  {ip:<16} {n}")
    print("Top targeted usernames:")
    for user, n in by_user.most_common(5):
        print(f"  {user:<16} {n}")
    print(f"Saved to {args.output}")


if __name__ == "__main__":
    main()
