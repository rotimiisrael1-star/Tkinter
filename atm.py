import tkinter as tk
from tkinter import messagebox


# Fake Account Database

accounts = {
    "12345": {"pin": "6789", "balance": 1000}  # card_no : {pin, balance}
}

current_account = None  # Track logged-in account

# Functions

def go_to_login():
    clear_screen()
    tk.Label(root, text="Login", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(pady=10)

    tk.Label(root, text="Card Number:", bg="#2c3e50", fg="white").pack()
    card_entry = tk.Entry(root)
    card_entry.pack()

    tk.Label(root, text="PIN:", bg="#2c3e50", fg="white").pack()
    pin_entry = tk.Entry(root, show="*")
    pin_entry.pack()

    def login():
        global current_account
        card = card_entry.get()
        pin = pin_entry.get()

        if card in accounts and accounts[card]["pin"] == pin:
            current_account = card
            messagebox.showinfo("Login Success", "Welcome to Techworld Bank ATM!")
            main_menu()
        else:
            messagebox.showerror("Error", "Invalid Card Number or PIN")

    tk.Button(root, text="Login", command=login, bg="#27ae60", fg="white").pack(pady=10)
    tk.Button(root, text="Back", command=greeting_page, bg="#c0392b", fg="white").pack()


def main_menu():
    clear_screen()
    tk.Label(root, text="Main Menu", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(pady=10)

    tk.Button(root, text="Check Balance", width=20, command=check_balance).pack(pady=5)
    tk.Button(root, text="Deposit", width=20, command=deposit).pack(pady=5)
    tk.Button(root, text="Withdraw", width=20, command=withdraw).pack(pady=5)
    tk.Button(root, text="Logout", width=20, command=greeting_page).pack(pady=5)
    #tk.Button(root, text="Exit", width=20, command=root.destroy).pack(pady=5)


def check_balance():
    balance = accounts[current_account]["balance"]
    messagebox.showinfo("Balance", f"Your current balance is: ${balance}")


def deposit():
    def do_deposit():
        amount = amount_entry.get()
        if amount.isdigit():
            accounts[current_account]["balance"] += int(amount)
            messagebox.showinfo("Success", f"${amount} deposited successfully!")
            main_menu()
        else:
            messagebox.showerror("Error", "Enter a valid amount")

    clear_screen()
    tk.Label(root, text="Deposit", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(pady=10)
    tk.Label(root, text="Enter amount:", bg="#2c3e50", fg="white").pack()
    amount_entry = tk.Entry(root)
    amount_entry.pack()
    tk.Button(root, text="Deposit", command=do_deposit, bg="#27ae60", fg="white").pack(pady=10)
    tk.Button(root, text="Back", command=main_menu, bg="#c0392b", fg="white").pack()


def withdraw():
    def do_withdraw():
        amount = amount_entry.get()
        if amount.isdigit():
            amount = int(amount)
            if amount <= accounts[current_account]["balance"]:
                accounts[current_account]["balance"] -= amount
                messagebox.showinfo("Success", f"${amount} withdrawn successfully!")
                main_menu()
            else:
                messagebox.showerror("Error", "Insufficient funds")
        else:
            messagebox.showerror("Error", "Enter a valid amount")

    clear_screen()
    tk.Label(root, text="Withdraw", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white").pack(pady=10)
    tk.Label(root, text="Enter amount:", bg="#2c3e50", fg="white").pack()
    amount_entry = tk.Entry(root)
    amount_entry.pack()
    tk.Button(root, text="Withdraw", command=do_withdraw, bg="#27ae60", fg="white").pack(pady=10)
    tk.Button(root, text="Back", command=main_menu, bg="#c0392b", fg="white").pack()



# Utility Functions

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


def greeting_page():
    clear_screen()
    root.configure(bg="#2c3e50")
    tk.Label(root, text="💳 Techworld Bank ATM", font=("Arial", 18, "bold"),
             fg="white", bg="#2c3e50").pack(pady=20)

    tk.Label(root, text="Welcome!\nPlease insert your card\nor press START to continue.",
             font=("Arial", 12), fg="white", bg="#2c3e50").pack(pady=20)

    button_frame = tk.Frame(root, bg="#2c3e50")
    button_frame.pack(pady=30)

    tk.Button(button_frame, text="START", font=("Arial", 12, "bold"),
              width=10, bg="#27ae60", fg="white", command=go_to_login).grid(row=0, column=0, padx=10)

    tk.Button(button_frame, text="EXIT", font=("Arial", 12, "bold"),
              width=10, bg="#c0392b", fg="white", command=root.destroy).grid(row=0, column=1, padx=10)

    tk.Label(root, text="Secure • Fast • Reliable",
             font=("Arial", 10, "italic"), fg="white", bg="#2c3e50").pack(side="bottom", pady=10)


# ------------------------------
# Main Program
# ------------------------------
root = tk.Tk()
root.title("ATM Machine")
root.geometry("400x400")
root.configure(bg="#2c3e50")

greeting_page()

root.mainloop()