import os
import hashlib
import json
import argparse

BASELINE_FILE = "baseline.json"

def calculate_sha256(filepath):
    """Generates the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(8192):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"[-] Could not read file {filepath}: {e}")
        return None

def get_target_files(path):
    """Returns a list of file paths (handles both single file and directories)."""
    file_list = []
    if os.path.isfile(path):
        file_list.append(path)
    elif os.path.isdir(path):
        for root, _, files in os.walk(path):
            for file in files:
                # Avoid hashing our own baseline file if saved in the same folder
                full_path = os.path.join(root, file)
                if not full_path.endswith(BASELINE_FILE):
                    file_list.append(full_path)
    return file_list

def initialize_baseline(target_path):
    """Creates/re-initializes the saved baseline hashes."""
    print(f"[*] Initializing baseline for target: {target_path}")
    files = get_target_files(target_path)
    baseline_data = {}

    for file in files:
        file_hash = calculate_sha256(file)
        if file_hash:
            baseline_data[file] = file_hash

    with open(BASELINE_FILE, 'w') as f:
        json.dump(baseline_data, f, indent=4)

    print(f"[+] Baseline successfully saved to '{BASELINE_FILE}' ({len(baseline_data)} files hashed).\n")

def check_integrity(target_path):
    """Compares current files against the baseline."""
    if not os.path.exists(BASELINE_FILE):
        print(f"[-] No baseline found! Run with '--init' first to create baseline.")
        return

    with open(BASELINE_FILE, 'r') as f:
        baseline_data = json.load(f)

    current_files = get_target_files(target_path)
    current_hashes = {}

    # Hash current files
    for file in current_files:
        h = calculate_sha256(file)
        if h:
            current_hashes[file] = h

    print("\n--- INTEGRITY CHECK REPORT ---")
    tampering_detected = False

    # Check for modified or deleted files
    for path, old_hash in baseline_data.items():
        if path not in current_hashes:
            print(f"[!] DELETED: {path}")
            tampering_detected = True
        elif current_hashes[path] != old_hash:
            print(f"[ALERT] MODIFIED/TAMPERED: {path}")
            tampering_detected = True

    # Check for newly created files
    for path in current_hashes:
        if path not in baseline_data:
            print(f"[!] NEW FILE DETECTED: {path}")
            tampering_detected = True

    if not tampering_detected:
        print("[+] All files intact. No unauthorized changes detected.")
    print("------------------------------\n")

def main():
    parser = argparse.ArgumentParser(description="Log File Integrity Checker")
    parser.add_argument("path", help="Path to a single file or directory to monitor")
    parser.add_argument("--init", action="store_true", help="Initialize or reset baseline hashes")
    
    args = parser.parse_args()

    if not os.path.exists(args.path):
        print("[-] Target path does not exist.")
        return

    if args.init:
        initialize_baseline(args.path)
    else:
        check_integrity(args.path)

if __name__ == "__main__":
    main()