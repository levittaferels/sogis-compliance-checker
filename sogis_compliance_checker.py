import csv
import re

# Load reference hex codes
ref = set()
with open("sogis_ref.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 1: continue
        code = row[0].strip("()").lower()
        ref.add(code)

# Lists for clean names only
pass_names, fail_names = [], []
# Lists for names with hex codes
pass_full, fail_full = [], []

# Read input file
with open("cipher_input.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line: continue

        # 1. Extract hex (e.g., 0xc030)
        match = re.search(r'0x[0-9a-fA-F]{4}', line)
        
        # 2. Extract clean name (removes "Cipher Suite:" and hex parens)
        name = re.sub(r'Cipher Suite:|\(0x[0-9a-fA-F]{4}\)', '', line).strip()

        if match:
            code = match.group(0).lower()
            full_entry = f"{name} ({code})"
            
            if code in ref:
                pass_names.append(name)
                pass_full.append(full_entry)
            else:
                fail_names.append(name)
                fail_full.append(full_entry)
        else:
            fail_names.append(name)
            fail_full.append(name)

# Helper function to save files
def save_list(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        for item in sorted(set(data)): # Sort and remove duplicates
            f.write(item + "\n")

# Save all four versions
save_list("test_pass.txt", pass_names)
save_list("test_failed.txt", fail_names)
save_list("test_pass_full.txt", pass_full)
save_list("test_failed_full.txt", fail_full)

print(f"Done! Created 4 files.\nPASS: {len(set(pass_names))}\nFAILED:{len(set(fail_names))}")