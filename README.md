# Py Port Scanner 

## Description
A Python-based port scanner for educational cybersecurity purposes.  
It scans open ports on a target IP or domain and classifies security risk levels.

---

## Features
- Fast multithreaded port scanning
- Service detection (SSH, HTTP, FTP, etc.)
- Risk level classification (LOW / MEDIUM / HIGH)
- Export results to TXT and JSON
- CLI arguments support

---

## Usage

Run the tool:

```bash
python main.py 127.0.0.1 --start 1 --end 1024