from flask import Flask, render_template, request, send_file
from cryptography.fernet import Fernet
import os
import base64
import hashlib

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ENCRYPTED_FOLDER = "encrypted"
DECRYPTED_FOLDER = "decrypted"


def generate_key(password):
    password_bytes = password.encode()
    key = hashlib.sha256(password_bytes).digest()
    return base64.urlsafe_b64encode(key)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/encrypt", methods=["POST"])
def encrypt_file():
    file = request.files["file"]
    password = request.form["password"]

    if file.filename == "" or password == "":
        return render_template(
            "index.html",
            message="Please upload a file and enter a password."
        )

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    key = generate_key(password)
    fernet = Fernet(key)

    with open(filepath, "rb") as original_file:
        original_data = original_file.read()

    encrypted_data = fernet.encrypt(original_data)

    encrypted_path = os.path.join(
        ENCRYPTED_FOLDER,
        file.filename + ".encrypted"
    )

    with open(encrypted_path, "wb") as encrypted_file:
        encrypted_file.write(encrypted_data)

    return send_file(encrypted_path, as_attachment=True)


@app.route("/decrypt", methods=["POST"])
def decrypt_file():
    file = request.files["file"]
    password = request.form["password"]

    if file.filename == "" or password == "":
        return render_template(
            "index.html",
            message="Please upload an encrypted file and enter the password."
        )

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    key = generate_key(password)
    fernet = Fernet(key)

    try:
        with open(filepath, "rb") as encrypted_file:
            encrypted_data = encrypted_file.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        original_filename = file.filename.replace(".encrypted", "")
        decrypted_path = os.path.join(
            DECRYPTED_FOLDER,
            original_filename
        )

        with open(decrypted_path, "wb") as decrypted_file:
            decrypted_file.write(decrypted_data)

        return send_file(decrypted_path, as_attachment=True)

    except:
        return render_template(
            "index.html",
            message="Wrong password or invalid encrypted file."
        )


if __name__ == "__main__":
    app.run(debug=True)