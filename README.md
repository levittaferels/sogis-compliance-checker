# SOGIS Cipher Compliance Checker v1.3

A specialized tool designed to automate the evaluation of cryptographic ciphers against SOGIS 1.3 standards. It streamlines cryptographic audits by instantly categorizing results into **"Passed"** or **"Failed"** status, an essential utility for network traffic analysis and security compliance.

## Features
* Universal Compatibility: Processes any text-based cipher suite list or raw diagnostic files.
* Automated Sorting: Instantly organizes data into compliance-based subdirectories for easy review.

## Execution Steps
1. Prepare Input: Place your cipher list (in `.txt` format) into the `cipher_input/` folder.
2. Run Analysis: Execute the main script to process the data.
3. Review Output: View the organized results within the `Passed/` and `Failed/` directories.

## Use Case: Analyzing Wireshark Traffic
To classify ciphers extracted from network traffic, follow these steps:
1. Open your `.pcap` file in Wireshark.
2. Navigate to: `Client Hello` → `TLS Record Layer` → `Handshake Protocol` → `Cipher Suites`.
3. Extract: Right-click **Cipher Suites** and select `Copy` → `All Visible Selected Tree Items`.
4. Save: Paste the content into `cipher_input.txt` and save the file.
5. Run the Checker: `python sogis_compliance_checker.py`

## Technical Standards
[SOGIS Agreed Cryptographic Mechanisms v1.3, February 2023](https://sogis.eu)