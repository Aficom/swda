import tkinter as tk
from tkinter import messagebox

def calculate_product():
    """Retrieves inputs, calculates the product, and updates the UI."""
    try:
        # Retrieve the text from the entry fields and convert to floats
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        
        # Calculate the product
        product = num1 * num2
        
        # Update the result label
        label_result.config(text=f"Result: {product}")
        
    except ValueError:
        # Show an error dialog if the inputs aren't valid numbers
        messagebox.showerror("Invalid Input", "Please enter valid numbers in both fields.")

# 1. Set up the main application window
root = tk.Tk()
root.title("Product Calculator")
root.geometry("300x250") # Set the width and height of the window

# 2. Create and place the label and entry for the first number
label_num1 = tk.Label(root, text="Enter first number:")
label_num1.pack(pady=(20, 5)) # Add some vertical padding

entry_num1 = tk.Entry(root)
entry_num1.pack(pady=5)

# 3. Create and place the label and entry for the second number
label_num2 = tk.Label(root, text="Enter second number:")
label_num2.pack(pady=5)

entry_num2 = tk.Entry(root)
entry_num2.pack(pady=5)

# 4. Create and place the calculate button
# The 'command' parameter links the button click to our function
btn_calculate = tk.Button(root, text="Calculate", command=calculate_product)
btn_calculate.pack(pady=15)

# 5. Create and place the label to display the final result
label_result = tk.Label(root, text="Result: --", font=("Helvetica", 12, "bold"))
label_result.pack(pady=5)

# 6. Start the Tkinter event loop
root.mainloop()