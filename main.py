import tkinter as tk

# Function to check password strength
def check_strength():
    password = entry_password.get()
    length = len(password)

    if length == 0:
        label_result.config(text="Please enter a password", fg="black")
    elif length < 6:
        label_result.config(text="Weak Password", fg="red")
    elif 6 <= length < 10:
        label_result.config(text="Moderate Password", fg="orange")
    else:
        label_result.config(text="Strong Password", fg="green")

# Function to clear input and result
def reset():
    entry_password.delete(0, tk.END)
    label_result.config(text="")

# --- GUI Setup ---
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(bg="#A79898")
root.resizable(False, False)

# Title label
label_title = tk.Label(root, text=" Password Strength Checker", font=("Arial", 16, "bold"), bg="#763030")
label_title.pack(pady=20)

# Entry box for password
entry_password = tk.Entry(root, width=25, font=("Arial", 14), show="*", justify="center")
entry_password.pack(pady=10)

# Button to check strength
btn_check = tk.Button(root, text="Check Strength", font=("Arial", 12), command=check_strength)
btn_check.pack(pady=10)

# Label to show strength result
label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f0f0f0")
label_result.pack(pady=10)

# Reset button
btn_reset = tk.Button(root, text="Reset", font=("Arial", 12), command=reset)
btn_reset.pack(pady=5)

# Run the app
root.mainloop()