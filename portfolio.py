import smtplib
from email.message import EmailMessage
from datetime import datetime
from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "szoco-portfolio-secret-key"

# Email Configuration
GMAIL_USER = "aidenike101@gmail.com"
GMAIL_APP_PASSWORD = "tppm uieq nutx qdqu"


def send_email(sender_name, sender_email, message_body):
    msg = EmailMessage()
    msg["Subject"] = f"New Portfolio Inquiry from {sender_name}"
    msg["From"] = GMAIL_USER
    msg["To"] = GMAIL_USER
    msg["Reply-To"] = sender_email

    msg.set_content(
        f"Name: {sender_name}\n"
        f"Email: {sender_email}\n"
        f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        f"Message:\n{message_body}"
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(GMAIL_USER, GMAIL_APP_PASSWORD.replace(" ", ""))
        smtp.send_message(msg)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill in all fields before sending.", "error")
            return redirect("/#contact")

        # 1. Save a local backup in your portfolio folder
        with open("messages.txt", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {name} ({email}):\n{message}\n{'-'*40}\n")

        # 2. Send to your Gmail inbox
        try:
            send_email(name, email, message)
            flash("Thank you! Your message has been sent directly to my inbox.", "success")
        except Exception as e:
            print(f"Email error: {e}")
            flash("Message saved locally, but email delivery failed. Please check SMTP settings.", "error")

        return redirect("/#contact")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=False)