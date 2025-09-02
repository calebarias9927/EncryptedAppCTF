# AES-ECB Encryption Exploit - Intermediate Challenge

## Details

- **Difficulty**: Intermediate
- **Category**: Cryptography
- **Domain**:
  - Web Application: `http://127.0.0.1:5000`
- **Flag**: `CTF{3ncryption_1s_h4rd}`

## Description

This challenge involves a web application that uses AES encryption in ECB (Electronic Codebook) mode to encrypt user input and a hidden flag. Your goal is to exploit the vulnerability in ECB mode to decrypt the flag.

## Deployment

To deploy the challenge, follow these steps:

1. **Set Up the Environment**:
   - Ensure you have Python 3.x, Flask, and PyCryptodome installed.
   - Clone this repository to your local machine:
     ```bash
     git clone https://github.com/ssrdio/VI-challenges-swoop/tree/ctf-caleb-intermediate/enctrypted_app
     cd encrypted_app
     ```

2. **Run the Flask Application**:
   - Start the Flask web application:
     ```bash
     python3 app.py
     ```
   - The application will be accessible at `http://127.0.0.1:5000`.

3. **Access the Web Application**:
   - Open a web browser and navigate to `http://127.0.0.1:5000`.
   - Use the form to encrypt text and visit `/flag` to get the encrypted flag.

## Why `http://127.0.0.1:5000/` Works but `http://10.0.2.15:5000/` Does Not

- **`127.0.0.1`**: This is the loopback address, which refers to the local machine. When you access `http://127.0.0.1:5000/` from your Windows host, VirtualBox's port forwarding ensures the request is routed to the Flask application running on the Ubuntu VM.
- **`10.0.2.15`**: This is the IP address of the Ubuntu VM within the VirtualBox NAT network. It is not directly accessible from your Windows host unless you configure port forwarding or switch to a bridged network adapter.

By default, VirtualBox uses NAT (Network Address Translation) for the VM, which isolates the VM's network from the host. Port forwarding (as described in the setup) allows you to access the VM's services (e.g., Flask) from the host using `127.0.0.1`.

## Solution / Write-Up

### Step 1: Analyze the Encryption
- The web application uses AES in ECB mode, which encrypts identical plaintext blocks into identical ciphertext blocks.
- Encrypt a known plaintext (e.g., `AAAAAAAAAAAAAAAA`) and observe the encrypted output.

### Step 2: Exploit the Vulnerability
- Use the provided `decrypt_flag.py` script to decrypt the flag.
- Update the script with the encrypted flag and known ciphertext.

### Step 3: Decrypt the Flag
- Run the decryption script:
  ```bash
  python3 decrypt_flag.py