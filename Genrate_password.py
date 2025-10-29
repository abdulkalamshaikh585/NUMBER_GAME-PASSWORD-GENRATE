import tkinter as tk
import random
import string

# Generate password function
def generate_password():
    length = 10
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    entry.delete(0, tk.END)
    entry.insert(0, password)

# GUI Setup
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x200")
root.config(bg="#1e1e1e")

label = tk.Label(root, text="🔐 Random Password Generator", font=("Arial", 14, "bold"), bg="#1e1e1e", fg="white")
label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), width=25, justify="center")
entry.pack(pady=10)

button = tk.Button(root, text="Generate Password", command=generate_password, font=("Arial", 12, "bold"), bg="#00b894", fg="white")
button.pack(pady=10)

root.mainloop()
