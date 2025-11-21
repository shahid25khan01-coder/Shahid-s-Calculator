pip install Pillow
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk  # Required for image display
import math

# ---------- FUNCTIONALITY ----------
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

def perform_advanced_operation(op, num1, num2=None):
    if op == "Power":
        return math.pow(num1, num2)
    elif op == "Square Root":
        if num1 < 0:
            raise ValueError("Cannot take square root of a negative number.")
        return math.sqrt(num1)
    elif op == "Logarithm":
        if num1 <= 0:
            raise ValueError("Logarithm undefined for numbers <= 0.")
        return math.log10(num1)  # base-10 log
    elif op == "Factorial":
        if num1 < 0 or not float(num1).is_integer():
            raise ValueError("Factorial is only defined for non-negative integers.")
        return math.factorial(int(num1))
    else:
        raise ValueError("Invalid advanced operation.")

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

# ---------- UI CALLBACK ----------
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

        result_label.config(text=f"Result: {result}")
    
    except ValueError as ve:
        messagebox.showerror("Input Error", str(ve))
    except ZeroDivisionError as zde:
        messagebox.showerror("Math Error", str(zde))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def update_operations(*args):
    op_type = operation_type.get()
    if op_type == "Basic":
        operation['values'] = ["Add", "Subtract", "Multiply", "Divide", "Modulus"]
        entry2.configure(state='normal')
    elif op_type == "Advanced":
        operation['values'] = ["Power", "Square Root", "Logarithm", "Factorial"]
        if op in ["Square Root", "Logarithm", "Factorial"]:
            entry2.delete(0, tk.END)
            entry2.configure(state='disabled')
        else:
            entry2.configure(state='normal')
    elif op_type == "Trigonometric":
        operation['values'] = ["sin", "cos", "tan"]
        entry2.delete(0, tk.END)
        entry2.configure(state='disabled')

# ---------- UI SETUP ----------
root = tk.Tk()
root.title("All-Rounder Calculator")

# ---------- Load and Display Image ----------
try:
    img = Image.open("/mnt/data/Gemini_Generated_Image_vec9wfvec9wfvec9.png")
    img = img.resize((500, 350), Image.Resampling.LANCZOS)  # Resize to fit window nicely
    photo = ImageTk.PhotoImage(img)

    img_label = tk.Label(root, image=photo)
    img_label.image = photo  # Keep reference to prevent garbage collection
    img_label.grid(row=0, column=0, columnspan=2, pady=(10, 20))
except Exception as e:
    messagebox.showwarning("Image Load Failed", f"Could not load image:\n{e}")

# ---------- Widgets ----------
ttk.Label(root, text="Operation Type:").grid(row=1, column=0, padx=10, pady=5)
operation_type = ttk.Combobox(root, values=["Basic", "Advanced", "Trigonometric"], state="readonly")
operation_type.grid(row=1, column=1, padx=10, pady=5)
operation_type.set("Basic")
operation_type.bind("<<ComboboxSelected>>", update_operations)

ttk.Label(root, text="Operation:").grid(row=2, column=0, padx=10, pady=5)
operation = ttk.Combobox(root, values=[], state="readonly")
operation.grid(row=2, column=1, padx=10, pady=5)

ttk.Label(root, text="Input 1:").grid(row=3, column=0, padx=10, pady=5)
entry1 = ttk.Entry(root)
entry1.grid(row=3, column=1, padx=10, pady=5)

ttk.Label(root, text="Input 2 (if needed):").grid(row=4, column=0, padx=10, pady=5)
entry2 = ttk.Entry(root)
entry2.grid(row=4, column=1, padx=10, pady=5)

calc_button = ttk.Button(root, text="Calculate", command=calculate)
calc_button.grid(row=5, column=0, columnspan=2, padx=10, pady=15)

result_label = ttk.Label(root, text="Result: ")
result_label.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

# Initialize dropdown values
update_operations()

# ---------- Launch ----------
root.mainloop()
