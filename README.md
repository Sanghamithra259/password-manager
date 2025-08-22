# Encrypted Password Manager

A **Python-based secure password manager** that encrypts all stored credentials using **AES (Fernet)**. Protect your passwords with a **master password**, and easily **add, view, delete, or list** them via a simple **command-line interface**. All sensitive data is stored locally in **encrypted form**.  

---

## Features
- Master password protection  
- Add, view, delete, and list passwords  
- Encrypted local storage using `cryptography`  
- Cross-platform CLI  

---

## How It Works
1. **First Run**: Set a master password. This generates a cryptographic key to encrypt all stored passwords.  
2. **Subsequent Runs**: Enter the master password to unlock your password vault.  
3. **Operations**: Add new passwords, view existing ones, delete unwanted entries, or list all saved sites.  
4. All passwords are encrypted before saving and decrypted only in memory.  

---

## Installation
1. Clone the repository:

```bash
git clone https://github.com/Sanghamithra259/password-manager.git
cd password-manager
