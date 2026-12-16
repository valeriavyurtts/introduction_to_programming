import tkinter as tk
import requests
from PIL import Image, ImageTk
from io import BytesIO


def show_cat():
    response = requests.get("https://catfact.ninja/fact", timeout=10)
    data = response.json()
    fact_label.config(text=data["fact"])

    response = requests.get("https://cataas.com/cat", timeout=10)
    image = Image.open(BytesIO(response.content))
    image.thumbnail((350, 280))
    photo = ImageTk.PhotoImage(image)

    image_label.config(image=photo)
    image_label.image = photo


window = tk.Tk()
window.title("Milo's Cat Facts")
window.geometry("450x550")

title_label = tk.Label(window, text="Random Cat Facts", font=("Arial", 20))
title_label.pack(pady=15)

image_label = tk.Label(window)
image_label.pack(pady=10)

fact_label = tk.Label(window, text="", wraplength=400, font=("Arial", 12))
fact_label.pack(pady=15)

# TODO: Bug has been found. The button disappears (pushed down outside the frame) when the fact text is too long
button = tk.Button(window, text="Show another cat", command=show_cat)
button.pack(pady=10)

show_cat()
window.mainloop()