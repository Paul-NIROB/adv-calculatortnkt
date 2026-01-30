import tkinter as tk

# Main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("350x500")
root.config(bg="#1e1e2f")
root.resizable(False, False)

# Entry field
expression = ""
input_text = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=input_text,
    font=("Arial", 24),
    bg="#2c2c3e",
    fg="white",
    bd=0,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

# Functions
def press(num):
    global expression
    expression += str(num)
    input_text.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    input_text.set("")

# Button frame
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

# Button style
btn_style = {
    "font": ("Arial", 16),
    "bd": 0,
    "fg": "white",
    "width": 6,
    "height": 2
}

# Buttons
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '%', '+')
]

for row in buttons:
    row_frame = tk.Frame(frame, bg="#1e1e2f")
    row_frame.pack(pady=5)
    for btn in row:
        tk.Button(
            row_frame,
            text=btn,
            bg="#3a3a5e",
            command=lambda x=btn: press(x),
            **btn_style
        ).pack(side="left", padx=5)

# Last row
last_row = tk.Frame(frame, bg="#1e1e2f")
last_row.pack(pady=10)

tk.Button(last_row, text="C", bg="#ff4c4c", command=clear, **btn_style).pack(side="left", padx=5)
tk.Button(last_row, text="=", bg="#4caf50", command=equal, **btn_style).pack(side="left", padx=5, ipadx=20)

# Run app
root.mainloop()
