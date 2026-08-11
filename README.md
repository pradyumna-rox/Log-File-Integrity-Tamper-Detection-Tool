# 🛡️ Log File Integrity & Tamper Detection Tool

A lightweight, zero-dependency Python security utility designed to monitor and verify the integrity of application log files and system directories using **SHA-256 cryptographic hashing**. 

This tool establishes baseline hash signatures and detects file modifications, unexpected additions, or deletions—providing early detection against log wiping or tampering during security incidents.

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

### 1. Clone the Repository
```
git clone [https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git](https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git)
cd Log-File-Integrity-And-Tamper-Detection-Tool

### 2. Create / Initialize a Baseline
To capture the initial trusted state of a log directory or single file, run with the --init flag:

python checker.py /path/to/logs --init
Output: Generates a baseline.json file storing file paths and their respective SHA-256 hashes.

### 3. Run an Integrity Check
To verify current files against the saved baseline:

python checker.py /path/to/logs

### 4. Sample Report Output:

Plaintext
--- INTEGRITY CHECK REPORT ---
[ALERT] MODIFIED/TAMPERED: ./test_logs/app_access.log
[!] NEW FILE DETECTED: ./test_logs/unauthorized_script.sh
------------------------------
