
from flask import Flask, render_template, request, send_file
from encryption import encrypt_data
from decryption import decrypt_data

from cryptography.exceptions import InvalidTag
from werkzeug.utils import secure_filename

from io import BytesIO

app = Flask(__name__)

# Maximum upload size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# Encryption route
@app.route("/encrypt", methods=["POST"])
def encrypt():

    file = request.files.get("file")
    password = request.form.get("password", "")

    if file is None or file.filename == "":
        return render_template(
            "index.html",
            message="Please select a file!"
        )

    if not password:
        return render_template(
            "index.html",
            message="Please enter a password!"
        )

    filename = secure_filename(file.filename)

    if not filename:
        return render_template(
            "index.html",
            message="Invalid filename!"
        )

    data = file.read()

    if not data:
        return render_template(
            "index.html",
            message="Empty files are not allowed!"
        )

    # Encrypt the uploaded file
    encrypted_data = encrypt_data(data, password)

    # Create encrypted filename
    output_name = filename + ".sfv"

    return send_file(
        BytesIO(encrypted_data),
        as_attachment=True,
        download_name=output_name,
        mimetype="application/octet-stream"
    )

# Decryption route
@app.route("/decrypt", methods=["POST"])
def decrypt():

    file = request.files.get("file")
    password = request.form.get("password", "")

    if file is None or file.filename == "":
        return render_template(
            "index.html",
            message="Please select an encrypted file!"
        )

    if not password:
        return render_template(
            "index.html",
            message="Please enter your password!"
        )

    filename = secure_filename(file.filename)

    if not filename:
        return render_template(
            "index.html",
            message="Invalid filename!"
        )

    encrypted_data = file.read()

    try:

        # Decrypt uploaded file
        original_data = decrypt_data(
            encrypted_data,
            password
        )

        # Remove .sfv from the original filename
        if filename.lower().endswith(".sfv"):
            output_name = filename[:-4]
        else:
            output_name = "decrypted_file"

        return send_file(
            BytesIO(original_data),
            as_attachment=True,
            download_name=output_name,
            mimetype="application/octet-stream"
        )

    except (InvalidTag, ValueError):
        return render_template(
            "index.html",
            message="Decryption failed! Wrong password or invalid file."
        )

# Handle files exceeding the upload limit
@app.errorhandler(413)
def file_too_large(error):
    return render_template(
        "index.html",
        message="File too large! Maximum size is 5 MB."
    ), 413

if __name__ == "__main__":
    app.run(debug=True)