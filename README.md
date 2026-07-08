# 🛡️ Real-Time Security Log Analyzer & Threat Simulator

# 📋 Project Description
This repository contains a lightweight, automated intrusion detection tool written in Python. It mimics production Security Information and Event Management (SIEM) software by continuously monitoring local authentication logs, detecting brute-force login anomalies, extracting malicious IP addresses via regular expressions, and writing them to a localized firewall blocklist.

To allow for safe testing and local evaluation without a live enterprise cloud server, the project utilizes a localized simulation loop targeting a mock log storage system.

---

# 🚀 Key Features
 **State-Tracking Log Streaming:** Implements an infinite loop (`while True`) with file pointer manipulation (`log_file.seek(0, 2)`) to stream and process only NEW log lines appended after the monitor boots.

 **Regex Engine Extraction:** Leverages Python's native `re` library with a surgical token pattern (`\d{1,3}`) to isolate and capture clean IPv4 structures out of chaotic log strings.

 **Automated Mitigation Output:** Directly hooks into an external `blocklist.txt` file using append mode (`'a'`), instantly logging rogue addresses the millisecond a signature matches.

 **Zero-Configuration Sandbox:** Runs safely in a user-space workspace without requiring administrative `sudo` privileges or risking system log corruption.

---

# ⚙️ Technical Skills Highlighted
 **Python Systems Automation:** Advanced stream pointer arithmetic, non-blocking input handling, and automatic resource cleanups (`with` context managers).

 **Defensive Threat Architecture:** Signature-based telemetry tracking, dynamic blocklist generation, and parsing of unstructured string payloads into actionable security data.

