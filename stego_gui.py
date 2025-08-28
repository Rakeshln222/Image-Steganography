# stego_gui.py
import tkinter as tk
from tkinter import filedialog, messagebox
from stego_simple import encode_image, decode_image

def select_cover():
    path = filedialog.askopenfilename(filetypes=[("Image Files","*.png;*.bmp")])
    entry_cover.delete(0, tk.END)
    entry_cover.insert(0, path)

def encode():
    cover = entry_cover.get()
    text = txt_input.get("1.0", tk.END).strip()
    pwd = entry_pwd.get().strip()
    if not cover or not text:
        messagebox.showerror("Error", "Missing cover image or text")
        return
    out = "stego_out.png"
    encode_image(cover, text, out, password=pwd if pwd else None)
    messagebox.showinfo("Done", f"Message hidden! Saved as {out}")

def decode():
    stego = filedialog.askopenfilename(filetypes=[("Image Files","*.png;*.bmp")])
    if not stego: return
    pwd = entry_pwd.get().strip()
    try:
        msg = decode_image(stego, password=pwd if pwd else None)
        messagebox.showinfo("Hidden Message", msg)
    except Exception as e:
        messagebox.showerror("Error", f"Failed: {e}")

root = tk.Tk()
root.title("Image Steganography")

tk.Label(root, text="Cover Image:").pack()
entry_cover = tk.Entry(root, width=60); entry_cover.pack()
tk.Button(root, text="Browse", command=select_cover).pack()

tk.Label(root, text="Secret Text:").pack()
txt_input = tk.Text(root, height=5, width=60); txt_input.pack()

tk.Label(root, text="Password (optional):").pack()
entry_pwd = tk.Entry(root, show="*"); entry_pwd.pack()

tk.Button(root, text="Encode", command=encode).pack(pady=5)
tk.Button(root, text="Decode", command=decode).pack(pady=5)

root.mainloop()
