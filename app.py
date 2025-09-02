from flask import Flask, request, render_template_string
from Crypto.Cipher import AES
import base64
import os

app = Flask(__name__)

# Fixed key for encryption and decryption
key = b'16bytekey1234567'

# Custom encryption function
def encrypt(plaintext):
    cipher = AES.new(key, AES.MODE_ECB)
    padded_text = plaintext + (16 - len(plaintext) % 16) * chr(16 - len(plaintext) % 16)
    ciphertext = cipher.encrypt(padded_text.encode())
    return base64.b64encode(ciphertext).decode()

# Define the flag
FLAG = "CTF{3ncrypt10n_1s_h4rd}"

@app.route('/')
def index():
    return '''
    <h1>Encrypted Web Application</h1>
    <form action="/encrypt" method="post">
        <input type="text" name="data" placeholder="Enter text to encrypt">
        <input type="submit" value="Encrypt">
    </form>
    '''

@app.route('/encrypt', methods=['POST'])
def encrypt_data():
    data = request.form['data']
    encrypted_data = encrypt(data)
    return f'Encrypted Data: {encrypted_data}'

@app.route('/flag')
def get_flag():
    encrypted_flag = encrypt(FLAG)
    return f'Encrypted Flag: {encrypted_flag}'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
