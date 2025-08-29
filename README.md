
```markdown
# 🖼 Image Steganography Tool (Python + Tkinter)

## 📌 Overview
The **Image Steganography Tool** is a Python application that allows users to hide secret text messages inside images without visibly altering them.  
It uses the **Least Significant Bit (LSB)** technique to embed text into pixel values, ensuring that the hidden data is invisible to the human eye.  

To improve security, the project supports **password protection**. When enabled, the message is **encrypted** before embedding and requires the same password to decrypt it during extraction.  

The project also includes a **Tkinter-based GUI** for easy use — users can select images, enter text, add an optional password, and perform encode/decode operations seamlessly.

---

## 🚀 Features
- 🔒 Hide **secret text messages** inside images.
- 🖼 Supports **lossless formats** (PNG, BMP).
- 🔑 **Optional password encryption** using AES-based Fernet.
- 🎨 User-friendly **Tkinter GUI** for interaction.
- ✅ Encode and decode hidden text with just a few clicks.

---

## 🛠 Technologies Used
- **Python 3.x**
- [Pillow (PIL)](https://pypi.org/project/Pillow/) → Image processing
- [Cryptography](https://pypi.org/project/cryptography/) → Message encryption/decryption
- [Tkinter](https://docs.python.org/3/library/tkinter.html) → GUI development

---

## 📂 Project Structure
```

Image-Stegano-Tool/
│── stego\_simple.py   # Core encode/decode logic
│── stego\_gui.py      # Tkinter GUI interface
│── requirements.txt  # Required dependencies
│── README.md         # Project documentation
│── sample\_images/    # (Optional) test images

````

---

## ⚙️ Installation & Setup
1. Clone this repository or download the source code:
   ```bash
   git clone https://github.com/your-username/Image-Stegano-Tool.git
   cd Image-Stegano-Tool
````

2. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Usage

### 1. Run the GUI

```bash
python stego_gui.py
```

### 2. Encode a Message

* Select a **cover image** (PNG/BMP).
* Enter the **secret text message**.
* Optionally enter a **password**.
* Click **Encode** → The tool creates `stego_out.png` with the hidden message.

### 3. Decode a Message

* Open the **stego image** (`stego_out.png`).
* Enter the **password** (if used during encoding).
* Click **Decode** → The hidden message is displayed.

---

## 📖 Working Principle

* Uses the **Least Significant Bit (LSB)** technique:

  * Each pixel in an image has RGB values.
  * The **last bit (LSB)** of some pixel values is replaced with bits of the secret message.
  * Since only the last bit changes, the difference is **imperceptible** to the human eye.

* If a password is given, the secret text is **encrypted** before embedding.

  * Encryption: [Fernet (AES-based)](https://cryptography.io/en/latest/fernet/).
  * Decryption requires the same password to reveal the hidden text.

---

## 📌 Example

### Encoding

* Cover Image: `cover.png`
* Secret Message: `"Hello Rakesh!"`
* Output: `stego_out.png`

### Decoding

* Input Image: `stego_out.png`
* Output: `"Hello Rakesh!"`

---

## 🎯 Applications

* Secure communication (hidden messages).
* Digital watermarking.
* Confidential information sharing.
* Educational use for learning steganography & cryptography.

---

## ⚠️ Limitations

* Works only with **lossless images** (PNG, BMP).
* Limited storage capacity → depends on image size.
* Supports only **text hiding** (not full file hiding).

---

## 🔮 Future Enhancements

* Hide entire **files** (PDF, images, docs).
* Add **compression** to increase capacity.
* Web-based version using Flask/Django.
* More advanced steganography techniques (DCT, audio/video steganography).

---

## 👨‍💻 Author

* **Rakesh L N**
  Python Developer | AI/ML Enthusiast | Web Projects

