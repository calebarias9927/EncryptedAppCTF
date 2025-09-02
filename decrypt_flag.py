from Crypto.Cipher import AES
import base64

# Fixed key (must match the key used in app.py)
key = b'16bytekey1234567'  # Replace with your own 16-byte key

# Known plaintext and corresponding ciphertext
known_plaintext = "A" * 16
known_ciphertext = "tZhVVu7RhriGbBQhHK4NSuoffdyehpASu0MwKWqoywA="  # Replace with the actual ciphertext

# Decode the ciphertext
ciphertext = base64.b64decode(known_ciphertext)

# Decrypt the flag and remove padding
def decrypt(ciphertext, key):
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(ciphertext)

    # Remove PKCS7 padding
    padding_length = decrypted[-1]
    decrypted = decrypted[:-padding_length]  # Corrected this line

    # Debugging: Print intermediate values
    print("Key:", key)
    print("Decrypted (with padding):", decrypted)
    print("Padding length:", padding_length)

    return decrypted

# Encrypted flag (replace with the actual encrypted flag)
encrypted_flag = "DJ/o9NofLqSThIxP6o3TSIzKf55KeHP6IdhZF+7jZDE="  # Replace with the actual encrypted flag
encrypted_flag = base64.b64decode(encrypted_flag)

# Decrypt the flag
decrypted_flag = decrypt(encrypted_flag, key)

# Print the final decrypted flag
try:
    print("Decrypted flag:", decrypted_flag.decode())
except UnicodeDecodeError:
    print("Decrypted data is not valid UTF-8. Raw bytes:", decrypted_flag)
