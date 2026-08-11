# 🛡️ Log File Integrity & Tamper Detection Tool

A lightweight, zero-dependency Python security utility designed to monitor and verify the integrity of application log files and system directories using **SHA-256 cryptographic hashing**. 

### verify log integrity, detect tampering, run anywhere

## Description

Log File Integrity & Tamper Detection Tool is a lightweight, zero-dependency security utility designed to monitor and verify the integrity of critical application log files and system directories. It allows users to establish cryptographic baselines using SHA-256 hashing to detect unauthorized file modifications, additions, or deletions. This tool provides an essential layer of security to ensure logs remain authentic and untampered during incident investigations and security audits.

---

## 📌 Key Features

- **🔐 Cryptographic Integrity:** Uses SHA-256 hashing to generate unique digital fingerprints for target files.
- **📁 Directory & Single File Support:** Recursively scans nested folder structures or targets specific log files.
- **⚡ Memory Efficient:** Processes large log files in stream chunks (8KB) to prevent high memory usage.
- **🔍 Detection Types:** Identifies **MODIFIED**, **NEWLY ADDED**, and **DELETED** files.
- **🛠️ Zero External Dependencies:** Built using strictly native Python standard libraries for lightweight execution on server endpoints.
- **🔄 Baseline Management:** Easily initialize or reset saved baseline hashes with a dedicated `--init` flag.

---

## 🛠️ Tech Stack

- **Language:** Python 3.8+
- **Modules Used:** `os`, `hashlib`, `json`, `argparse`, `sys` *(Built-in)*

---

## 🚀 Installation & Usage

###  Clone the Repository
```bash
git clone [https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git](https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git)
cd Log-File-Integrity-And-Tamper-Detection-Tool

## Folder Structure

* `checker.py` : Main Python integrity checker script
* `baseline.json` : Database storing file paths and reference SHA-256 hashes
* `README.md` : Project documentation and setup guide
* `.gitignore` : Git file excluding log files and local baseline caches

## Usage & Commands

* Initialize Baseline: `python checker.py /path/to/logs --init`
* Run Integrity Check: `python checker.py /path/to/logs`

