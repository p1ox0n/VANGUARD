# VANGUARD

**Behavior-based threat detection and response for endpoints.**

VANGUARD monitors what is happening inside a computer instead of relying only on known malware signatures. It collects activity from processes, logins, startup items, and network connections, looks for suspicious behavior, assigns a threat score, and alerts defenders before an attack spreads.

## Why this exists
The 2017 NotPetya attack spread through trusted software, stolen credentials, and network movement, then destroyed data. Antivirus alone was not enough. VANGUARD explores how behavior-based detection can catch that kind of attack early, especially in environments like universities with many shared computers.

## Planned detections
- Mass file modification
- New programs set to run at startup (persistence)
- Many failed logins followed by a success
- Unusual outbound network connections

## Status
**v0.1.0-alpha**: data collection works (osquery -> SQLite). Detection, scoring, and dashboard are placeholders for the Beta.

## Quick start (Linux)
1. Install osquery: https://osquery.io/downloads
2. Set up Python:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run one collection cycle to test:
   ```bash
   python -m collector.collector --once
   ```
4. Run continuously (Ctrl+C to stop):
   ```bash
   python -m collector.collector
   ```
Data is saved to `vanguard.db` (SQLite).

## Roadmap
- v0.1.0 Alpha: data collection
- v0.5.0 Beta: detection, scoring, dashboard
- v1.0.0: Windows support and full testing

## Disclaimer
Attack simulations in this project are harmless and intended for isolated test environments only.
