import tkinter as tk
from PIL import Image, ImageTk  # Pillow for image handling

# Create main window
root = tk.Tk()
root.title("Jabbar Calculator")
root.geometry("400x450")

# Load background image
bg_image = Image.open("c:/Users/Jabbar/Desktop/pic/unnamed.jpg")
bg_image = bg_image.resize((400, 500), Image.BOX)
bg_photo = ImageTk.PhotoImage(bg_image)

# Set background
background_label = tk.Label(root, image=bg_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

# Input field
entry = tk.Entry(root, font=("Arial", 24), borderwidth=7, relief="groove", justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

# Global variable to store expression
expression = ""

# Button click handler
def button_click(value):
    global expression
    expression += str(value)
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

# Clear function
def clear():
    global expression
    expression = ""
    entry.delete(0, tk.END)

# Equal function
def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
        expression = result
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
        expression = ""

# Button layout
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', 'C', '+'),
    ('=',)
]

# Create buttons
for row_index, row in enumerate(buttons):
    for col_index, button_text in enumerate(row):
        if button_text == '=':
            btn = tk.Button(root, text=button_text, font=("Arial", 20), bg="green", fg="white",
                            command=equal)
            btn.grid(row=row_index+1, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)
        else:
            if button_text == 'C':
                cmd = clear
                color = "red"
            else:
                cmd = lambda val=button_text: button_click(val)
                color = "white"
            btn = tk.Button(root, text=button_text, font=("Arial", 30),
                            bg=color, command=cmd)
            btn.grid(row=row_index+1, column=col_index, sticky="nsew", padx=5, pady=5)

# Make buttons expand with window
for i in range(6):
    root.grid_rowconfigure(i, weight=2)
    if i < 4:
        root.grid_columnconfigure(i, weight=2)

# Run the app
root.mainloop()
