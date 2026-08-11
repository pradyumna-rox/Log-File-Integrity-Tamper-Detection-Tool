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
```bash
git clone [https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git](https://github.com/your-username/Log-File-Integrity-And-Tamper-Detection-Tool.git)
cd Log-File-Integrity-And-Tamper-Detection-Tool
