# Encrypted Password Manager

import json
import os
from cryptography.fernet import Fernet
import getpass
import base64
import hashlib

DATA_FILE = "passwords.json"
KEY_FILE = "master.key"

# 1️⃣ Master Key Setup
def generate_key(master_password):
    # Create a key from the master password using SHA256
    digest = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def load_master_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        master_password = getpass.getpass("Set a master password: ")
        key = generate_key(master_password)
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key

# 2️⃣ Load / Save Encrypted Passwords
def load_passwords(fernet):
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "rb") as f:
            encrypted_data = f.read()
            if encrypted_data:
                try:
                    data = fernet.decrypt(encrypted_data)
                    return json.loads(data.decode())
                except:
                    print("Wrong master password or corrupted data!")
                    return {}
    return {}

def save_passwords(passwords, fernet):
    data = json.dumps(passwords).encode()
    encrypted = fernet.encrypt(data)
    with open(DATA_FILE, "wb") as f:
        f.write(encrypted)

# 3️⃣ CLI Functions
def add_password(passwords):
    site = input("Enter site name: ")
    user = input("Enter username/email: ")
    pwd = getpass.getpass("Enter password: ")
    passwords[site] = {"username": user, "password": pwd}
    print(f"Password saved for {site}!")

def view_password(passwords):
    site = input("Enter site name to view: ")
    if site in passwords:
        print(f"Username: {passwords[site]['username']}")
        print(f"Password: {passwords[site]['password']}")
    else:
        print("No password found for this site.")

def delete_password(passwords):
    site = input("Enter site name to delete: ")
    if site in passwords:
        passwords.pop(site)
        print(f"Deleted password for {site}.")
    else:
        print("No password found for this site.")

def list_sites(passwords):
    print("Saved sites:")
    for site in passwords.keys():
        print("-", site)

# 4️⃣ Main Program
def main():
    key = load_master_key()
    fernet = Fernet(key)
    passwords = load_passwords(fernet)

    while True:
        print("\n--- Password Manager ---")
        print("1. Add Password")
        print("2. View Password")
        print("3. Delete Password")
        print("4. List Sites")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_password(passwords)
        elif choice == "2":
            view_password(passwords)
        elif choice == "3":
            delete_password(passwords)
        elif choice == "4":
            list_sites(passwords)
        elif choice == "5":
            save_passwords(passwords, fernet)
            print("Passwords saved securely. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
