import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2

from embed import embed_watermark
from extract import extract_watermark

original_path = ""
logo_path = ""

def upload_original():
    global original_path
    original_path = filedialog.askopenfilename()
    label1.config(text="Original Image Selected")

def upload_logo():
    global logo_path
    logo_path = filedialog.askopenfilename()
    label2.config(text="Logo Selected")

def embed():
    embed_watermark(original_path, logo_path, "watermarked.jpg")
    show_image("watermarked.jpg", panel1)
    label3.config(text="Watermark Embedded!")

def extract():
    extract_watermark(original_path, "watermarked.jpg", "extracted.png")
    show_image("extracted.png", panel2)
    label3.config(text="Logo Extracted!")

def show_image(path, panel):
    img = Image.open(path)
    img = img.resize((200,200))
    img = ImageTk.PhotoImage(img)
    panel.config(image=img)
    panel.image = img

root = tk.Tk()
root.title("Watermarking Dashboard")
root.geometry("600x500")

tk.Label(root, text="Watermarking Dashboard", font=("Arial",16)).pack(pady=10)

btn1 = tk.Button(root, text="Upload Original Image", command=upload_original)
btn1.pack()

label1 = tk.Label(root,text="")
label1.pack()

btn2 = tk.Button(root, text="Upload Logo", command=upload_logo)
btn2.pack()

label2 = tk.Label(root,text="")
label2.pack()

btn3 = tk.Button(root, text="Embed Watermark", command=embed)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="Extract Logo", command=extract)
btn4.pack()

label3 = tk.Label(root,text="")
label3.pack(pady=10)

# Image display areas
panel1 = tk.Label(root)
panel1.pack(side="left", padx=20)

panel2 = tk.Label(root)
panel2.pack(side="right", padx=20)

root.mainloop()