# Network & Infrastructure Monitoring Utilities

Python-based infrastructure monitoring and packet analysis utilities developed for observing server health, network activity, bandwidth utilization, and operational availability across Linux/Windows environments.

These tools were designed with a network operations and infrastructure reliability perspective to simulate lightweight monitoring utilities commonly used in operational environments.

---

# Projects Included

## 1. Packet Sniffer

A real-time packet inspection utility built using Python and Scapy for monitoring and analyzing network traffic.

### Features

- Real-time packet capture
- TCP/UDP/ICMP protocol detection
- Source and destination IP tracking
- Port analysis
- Packet size inspection
- Unique destination tracking
- Traffic logging
- HTTPS/HTTP/SSH traffic detection
- Configurable capture limits

### Technologies Used

- Python
- Scapy
- Networking Protocols
  - TCP
  - UDP
  - ICMP
  - IP

### Use Cases

- Network diagnostics
- Traffic analysis
- Protocol inspection
- Infrastructure monitoring
- Operational troubleshooting

---

# Sample Output

```text
[1] TCP | 192.168.1.5 -> 142.250.183.14 | SIZE=60 bytes
HTTPS Traffic Detected

Unique Destinations Found: 1/5
```

---

# Packet Sniffer Setup

## Install Dependencies

```bash
pip install scapy
```

## Windows Requirement

Install Npcap:

https://npcap.com/#download

Enable:
- WinPcap API-compatible Mode

## Run

Linux:

```bash
sudo python sniffer.py
```

Windows:

```bash
python sniffer.py
```

---

## 2. Linux Resource Monitoring Dashboard

A lightweight infrastructure monitoring dashboard developed using Python and psutil to monitor:

- CPU usage
- Memory usage
- Disk utilization
- Network throughput
- Process activity
- Bandwidth consumption

The dashboard performs iterative monitoring cycles and computes average upload/download throughput over configurable intervals.

---

# Features

- Real-time system monitoring
- CPU/Memory/Disk analytics
- Upload/Download speed analysis
- Iterative monitoring cycles
- Process monitoring
- High usage alerts
- Traffic throughput calculation
- Infrastructure performance logging

---

# Technologies Used

- Python
- psutil
- Linux/Windows system monitoring APIs

---

# Sample Output

```text
NETWORK & SYSTEM MONITOR - ITERATION 1

Monitoring network traffic for 10 seconds...

Uploaded: 1.22 MB
Downloaded: 18.45 MB

Average Upload Speed   : 0.12 MB/s
Average Download Speed : 1.84 MB/s
```

---

# Monitor Setup

## Install Dependencies

```bash
pip install psutil
```

## Run

```bash
python monitor.py
```

---

# Operational Perspective

These tools were developed to simulate lightweight infrastructure monitoring and operational diagnostics utilities used for:

- Server health analysis
- Device load monitoring
- Bandwidth utilization tracking
- Network diagnostics
- Infrastructure observability
- Operational troubleshooting
- Reliability monitoring

---

# Skills Demonstrated

- Networking Fundamentals
- TCP/IP Protocol Analysis
- Linux System Monitoring
- Infrastructure Observability
- Python Automation
- Operational Diagnostics
- Traffic Inspection
- Resource Monitoring
- Performance Analysis
- Log Management

---

# Future Improvements

- Multi-device monitoring
- Real-time dashboard UI
- SNMP integration
- Remote server monitoring
- Threshold-based alerting
- Database logging
- Grafana integration
- Prometheus exporter support
- Web dashboard
- Packet filtering engine
- Network anomaly detection

---

# Folder Structure

```text
network-projects/
│
├── packet-sniffer/
│   ├── sniffer.py
│   ├── packets.log
│   ├── requirements.txt
│  
│
├── linux-monitor/
│   ├── monitor.py
│   ├── system_stats.log
│   ├── requirements.txt
│  
```

---

# Author

Syed Kafilur Rehman
