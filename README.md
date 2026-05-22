# 🔐 Secure File Vault

A secure web application built with **Flask** and **Cryptography** that allows users to encrypt and decrypt files using password-based encryption.

---

## 🚀 Features

- 🔒 Encrypt files securely
- 🔓 Decrypt encrypted files using the correct password
- 🛡️ Password-based encryption system
- ⚡ Lightweight and fast Flask backend
- 🎨 Clean and responsive user interface
- ❌ Safe error handling for invalid passwords
- 📁 Supports multiple file types

---

## 🧰 Technologies Used

- Python
- Flask
- Cryptography (Fernet)
- HTML5
- CSS3

---

## 📂 Project Structure

```bash
secure-file-vault/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
├── encrypted/
└── decrypted/
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Gayathri-0809/Secure-File-Vault.git
```

### 2️⃣ Navigate into Project Folder

```bash
cd Secure-File-Vault
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Flask Application

```bash
python app.py
```

---

## 🌐 Running the Application

After running the server, open your browser and go to:

```bash
http://127.0.0.1:5000
```

---

## 🔐 How It Works

### Encryption Process

1. User uploads a file
2. User enters a password
3. Password is converted into a secure encryption key using SHA-256
4. File gets encrypted using Fernet encryption
5. Encrypted file is downloaded

### Decryption Process

1. User uploads encrypted file
2. User enters the correct password
3. File is decrypted securely
4. Original file is restored and downloaded

---

## 🔒 Security Concepts Used

### SHA-256 Hashing
Used for generating secure keys from passwords.

### Fernet Symmetric Encryption
Provides secure encryption and decryption using the same secret key.

### Exception Handling
Prevents crashes and safely handles wrong passwords or invalid files.

---

## 📸 Screenshots

<img width="940" height="497" alt="image" src="https://github.com/user-attachments/assets/c3f399ff-68eb-4b0e-bbd6-ee839b2b248b" />


---

## 🚀 Future Improvements

- 🌙 Dark/Light Mode
- 📦 Drag and Drop File Upload
- ☁️ Cloud Storage Integration
- 👤 User Authentication System
- 📊 File Encryption History
- 📱 Mobile Responsive Design

---
