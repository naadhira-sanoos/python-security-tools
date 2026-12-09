# python-security-tools
Python port scanner and log summariser (learning project)
# Python Security Tools (Learning Project)

Two small command-line tools built to practise Python, networking and log analysis.
This is an educational project, not production software.

## Tools
| Script | Purpose |
|---|---|
| `port_scanner.py` | Multithreaded TCP connect scanner that writes open ports to CSV |
| `log_summariser.py` | Parses an SSH auth log and counts failed logins per IP and username |

## Usage
```bash
python3 port_scanner.py 127.0.0.1 -s 1 -e 1024 -o scan_results.csv
python3 log_summariser.py sample_auth.log -o failed_logins.csv
```

## Legal and ethical note
Port scanning systems you do not own or have written permission to test may be illegal
(e.g. the UK Computer Misuse Act 1990, and equivalent laws in other countries).
I tested the scanner only on `127.0.0.1` and on my own lab machine.
`sample_auth.log` contains made-up entries using reserved documentation IP ranges.

## How it works
- **Scanner:** attempts a full TCP connection (`connect_ex`) to each port using a thread pool, then looks up the common service name.
- **Log summariser:** uses a regular expression to find "Failed password" lines and tallies them with `collections.Counter`.

## Results
[(c) Microsoft Corporation. All rights reserved.

C:\Users\xxx\Downloads\python-security-tools>python port_scanner.py 127.0.0.1 -s 1 -e 1024
Scanning 127.0.0.1 (127.0.0.1) ports 1-1024 ...
  135/tcp open  epmap
  445/tcp open  microsoft-ds
  902/tcp open  unknown
  912/tcp open  unknown
Done in 0:00:05.619613. 4 open port(s). Saved to scan_results.csv]

## What I learned
[- I learned how a TCP connect scan works: the scanner tries to complete a full
  connection to each port, and an open port accepts it while a closed port refuses it.
- I used Python threads (ThreadPoolExecutor) to scan many ports at once, which was
  much faster than checking them one by one.
- I learned to read command-line arguments with argparse and save results to a CSV
  file so they can be reused.
- For the log summariser, I used a regular expression to pull usernames and IP
  addresses out of failed-login lines, and counted them with Counter to spot
  repeated attempts from the same source.
- Limitations: it only scans TCP, it is easy for a firewall to detect, and it has
  no banner grabbing. I would add these next.
- I also learned why scanning must only be done on systems you own or have
  permission to test, which connects to what I studied in Cyber Law & Ethics.]

## Possible improvements
Banner grabbing, UDP scanning, IPv6, rate limiting, unit tests.
