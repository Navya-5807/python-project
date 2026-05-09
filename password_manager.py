import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import random
import string
from cryptography.fernet import Fernet

# --- CONFIGURATION ---
MASTER_PASSWORD = "mysecretadmin" 

# --- KEY MANAGEMENT ---
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    return open("key.key", "rb").read()

# Setup encryption
try:
    key = load_key()
except FileNotFoundError:
    write_key()
    key = load_key()

fer = Fernet(key)

# --- NEW FEATURE: PASSWORD GENERATOR ---
def generate_random_password(length=12):
    # Combines letters, numbers, and symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

# --- SECURITY: LOGIN SYSTEM ---
def login():
    attempts = 3
    while attempts > 0:
        guess = input(f"Enter Master Password ({attempts} attempts left): ")
        if guess == MASTER_PASSWORD:
            print("--- Access Granted ---\n")
            return True
        else:
            attempts -= 1
            print("Incorrect password!")
    print("Access Denied. Closing program.")
    return False

# --- FUNCTION: VIEW SAVED PASSWORDS ---
def view():
    try:
        with open('passwords.txt', 'r') as f:
            for line in f.readlines():
                data = line.rstrip()
                user, passw = data.split("|")
                print(f"User: {user} | Password: {fer.decrypt(passw.encode()).decode()}")
    except FileNotFoundError:
        print("No passwords saved yet.")

# --- FUNCTION: ADD NEW PASSWORD ---
def add():
    print("")
def view_stats():
    stats_data = []
    try:
        with open('passwords.txt', 'r') as f:
            for line in f.readlines():
                user,passw = line.rstrip().split("|")
                decrypted_pw = fer.decrypt(passw.encode()).decode()
                stats_data.append({'Account': user, 'Length': len(decrypted_pw)})
        df = pd.DataFrame(stats_data)
        print("\n--- WEEK 3: PANDAS DATA VIEW ---")
        print(df)

        avg_len = np.mean(df['Length'])
        print(f"\nAverage Password Complexity (Length): {avg_len:.2f}")
    except FileNotFoundError:
        print("No data found. Add some passwords first!")

    name = input('Account Name (e.g., Google): ')
    
    # Ask user if they want a random password
    choice = input("Do you want to generate a strong random password? (y/n): ").lower()
    
    if choice == 'y':
        pwd = generate_random_password()
        print(f"Generated Password: {pwd}")
    else:
        pwd = input("Enter your own password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")
    print(f"Successfully saved password for {name}!")

# --- MAIN PROGRAM LOOP ---
# --- WEEK 4: SEARCH FUNCTION ---
def search_password():
    account_to_find = input("Enter account name to search for: ").lower()
    data = []
    try:
        with open('passwords.txt', 'r') as f:
            for line in f.readlines():
                user, passw = line.rstrip().split("|")
                decrypted_pw = fer.decrypt(passw.encode()).decode()
                data.append({"Account": user, "Password": decrypted_pw})
        
        df = pd.DataFrame(data)
        result = df[df['Account'].str.lower() == account_to_find]
        
        if not result.empty:
            print("\n--- Found Account ---")
            print(result)
        else:
            print("Account not found.")
    except FileNotFoundError:
        print("No passwords saved yet.")

# --- WEEK 4: DATA VISUALIZATION (CHART) ---
def show_chart():
    data = []
    try:
        with open('passwords.txt', 'r') as f:
            for line in f.readlines():
                user, passw = line.rstrip().split("|")
                decrypted_pw = fer.decrypt(passw.encode()).decode()
                data.append({"Account": user, "Length": len(decrypted_pw)})
        
        df = pd.DataFrame(data)
        # Create a Bar Chart
        plt.bar(df['Account'], df['Length'], color='skyblue')
        plt.xlabel('Account Names')
        plt.ylabel('Password Length (Strength)')
        plt.title('Credential Strength Analysis')
        plt.show()
    except FileNotFoundError:
        print("No data available to create a chart.")
if login():
    while True:
        mode = input("\nSelect a mode: (view, add, stats, search, chart, or q to quit): ").lower()
        if mode == "q":
            break
        elif mode == "view":
            view()
        elif mode == "stats":
            view_stats()
        elif mode == "search": 
            search_password()
        elif mode == "chart":   
            show_chart()
        elif mode == "add":
            add()
        else:
            print("Invalid selection.")