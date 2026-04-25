import tkinter as tk
import random
import string

def generate_password():
    length = int(entry.get())
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for i in range(length))
    result_label.config(text=password)

root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Enter Length").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Generate Password", command=generate_password).pack()
result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
