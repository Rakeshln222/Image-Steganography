# stego_simple.py
from PIL import Image
from cryptography.fernet import Fernet
import base64, hashlib

# Create Fernet key from password
def make_key(password: str):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

# Encode text into image
def encode_image(input_img, secret_text, output_img, password=None):
    img = Image.open(input_img)
    encoded = img.copy()
    width, height = img.size
    index = 0

    # Encrypt if password given
    if password:
        f = Fernet(make_key(password))
        secret_text = f.encrypt(secret_text.encode()).decode()
    secret_text += "###"   # delimiter
    binary_secret = ''.join(format(ord(i), '08b') for i in secret_text)

    for row in range(height):
        for col in range(width):
            if index < len(binary_secret):
                r, g, b = img.getpixel((col, row))
                r = (r & ~1) | int(binary_secret[index])
                encoded.putpixel((col, row), (r, g, b))
                index += 1

    encoded.save(output_img)
    return True

# Decode hidden text from image
def decode_image(stego_img, password=None):
    img = Image.open(stego_img)
    binary_data = ""
    width, height = img.size

    for row in range(height):
        for col in range(width):
            r, g, b = img.getpixel((col, row))
            binary_data += str(r & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_text = ""
    for byte in all_bytes:
        decoded_text += chr(int(byte, 2))
        if decoded_text[-3:] == "###":
            decoded_text = decoded_text[:-3]
            break

    # Decrypt if password given
    if password:
        f = Fernet(make_key(password))
        decoded_text = f.decrypt(decoded_text.encode()).decode()

    return decoded_text
