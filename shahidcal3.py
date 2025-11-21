# 🧮 All-Rounder Calculator with Custom Image UI
# ------------------------------------------------------------
# Features:
# 1. Basic Operations: +, -, ×, ÷, Modulus
# 2. Advanced Operations: Power, Square Root, Logarithm, Factorial
# 3. Trigonometric Operations: sin, cos, tan
# ------------------------------------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
import math

# Try importing Pillow for image support (optional)
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

# ---------- BASIC OPERATIONS ----------
def perform_basic_operation(num1, num2, op):
    if op == "Add":
        return num1 + num2
    elif op == "Subtract":
        return num1 - num2
    elif op == "Multiply":
        return num1 * num2
    elif op == "Divide":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    elif op == "Modulus":
        return num1 % num2
    else:
        raise ValueError("Invalid basic operation.")

# ---------- ADVANCED OPERATIONS ----------
def perform_advanced_operation(op, num1, num2=None):
    if op == "Power":
        return math.pow(num1, num2)
    elif op == "Square Root":
        if num1 < 0:
            raise ValueError("Cannot take square root of a negative number.")
        return math.sqrt(num1)
    elif op == "Logarithm":
        if num1 <= 0:
            raise ValueError("Logarithm undefined for numbers ≤ 0.")
        return math.log10(num1)
    elif op == "Factorial":
        if num1 < 0 or not float(num1).is_integer():
            raise ValueError("Factorial is only defined for non-negative integers.")
        return math.factorial(int(num1))
    else:
        raise ValueError("Invalid advanced operation.")

# ---------- TRIGONOMETRIC OPERATIONS ----------
def perform_trig_operation(op, angle_deg):
    radians = math.radians(angle_deg)
    if op == "sin":
        return math.sin(radians)
    elif op == "cos":
        return math.cos(radians)
    elif op == "tan":
        if math.isclose(math.cos(radians), 0, abs_tol=1e-9):
            raise ValueError("Tangent is undefined for this angle.")
        return math.tan(radians)
    else:
        raise ValueError("Invalid trigonometric operation.")

# ---------- CALCULATE FUNCTION ----------
def calculate():
    try:
        op_type = operation_type.get()
        op = operation.get()
        num1 = float(entry1.get())

        if op_type == "Basic":
            num2 = float(entry2.get())
            result = perform_basic_operation(num1, num2, op)

        elif op_type == "Advanced":
            if op == "Power":
                num2 = float(entry2.get())
                result = perform_advanced_operation(op, num1, num2)
            else:
                result = perform_advanced_operation(op, num1)

        elif op_type == "Trigonometric":
            result = perform_trig_operation(op.lower(), num1)

        result_label.config(text=f"Result: {result:.6f}")

    except ValueError as ve:
        messagebox.showerror("Input Error", str(ve))
    except ZeroDivisionError as zde:
        messagebox.showerror("Math Error", str(zde))
    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------- UPDATE OPERATIONS ----------
def update_operations(*args):
    op_type = operation_type.get()
    if op_type == "Basic":
        operation['values'] = ["Add", "Subtract", "Multiply", "Divide", "Modulus"]
        entry2.configure(state='normal')

    elif op_type == "Advanced":
        operation['values'] = ["Power", "Square Root", "Logarithm", "Factorial"]
        entry2.configure(state='normal')
        op = operation.get()
        if op in ["Square Root", "Logarithm", "Factorial"]:
            entry2.delete(0, tk.END)
            entry2.configure(state='disabled')

    elif op_type == "Trigonometric":
        operation['values'] = ["sin", "cos", "tan"]
        entry2.delete(0, tk.END)
        entry2.configure(state='disabled')

# ---------- GUI SETUP ----------
root = tk.Tk()
root.title("Shahid's All-Rounder Calculator")
root.geometry("520x640")
root.resizable(False, False)
root.configure(bg="#f8f9fa")

# ---------- DISPLAY IMAGE IN UI ----------
# img = Image.open(r"C:\Users\Abcom\Downloads\Gemini_Generated_Image_p3fg8np3fg8np3fg.png")
if PIL_AVAILABLE:
    try:
        img_path = (r"C:\Users\Abcom\Downloads\Gemini_Generated_Image_p3fg8np3fg8np3fg.png")
        img = Image.open(img_path)
        img = img.resize((480, 250), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(img)
        img_label = tk.Label(root, image=photo, bg="#f8f9fa")
        img_label.image = photo  # Don't remove this line!
        img_label.pack(pady=10)
    except Exception as e:
        print("Image load failed:", e)
        tk.Label(root, text="🧮 Shahid's All-Rounder Calculator", font=("Arial", 18, "bold"), bg="#f8f9fa").pack(pady=15)
else:
    tk.Label(root, text="🧮 Shahid's All-Rounder Calculator", font=("Arial", 18, "bold"), bg="#f8f9fa").pack(pady=15)

# ---------- WIDGETS ----------
frame = ttk.Frame(root, padding=20)
frame.pack()

ttk.Label(frame, text="Operation Type:").grid(row=0, column=0, padx=10, pady=5)
operation_type = ttk.Combobox(frame, values=["Basic", "Advanced", "Trigonometric"], state="readonly")
operation_type.grid(row=0, column=1, padx=10, pady=5)
operation_type.set("Basic")
operation_type.bind("<<ComboboxSelected>>", update_operations)

ttk.Label(frame, text="Operation:").grid(row=1, column=0, padx=10, pady=5)
operation = ttk.Combobox(frame, values=[], state="readonly")
operation.grid(row=1, column=1, padx=10, pady=5)

ttk.Label(frame, text="Input 1:").grid(row=2, column=0, padx=10, pady=5)
entry1 = ttk.Entry(frame)
entry1.grid(row=2, column=1, padx=10, pady=5)

ttk.Label(frame, text="Input 2 (if needed):").grid(row=3, column=0, padx=10, pady=5)
entry2 = ttk.Entry(frame)
entry2.grid(row=3, column=1, padx=10, pady=5)

calc_button = ttk.Button(frame, text="Calculate", command=calculate)
calc_button.grid(row=4, column=0, columnspan=2, pady=15)

result_label = ttk.Label(frame, text="Result: ", font=("Arial", 12, "bold"))
result_label.grid(row=5, column=0, columnspan=2, pady=10)

# Initialize dropdown values
update_operations()

# ---------- START APP ----------
root.mainloop()
