from flask import Flask, render_template, request, session
import smtplib
import random

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for sessions

# Gmail credentials (use App Password, not Gmail login password)
SENDER_EMAIL = "sasikumar88868@gmail.com"
PASSWORD = "woaf lysh arrs ahnc"   # replace with your Gmail app password

@app.route("/")
def home():
    return render_template("index.html", message=None, error=None, step="subscribe")

@app.route("/subscribe", methods=["POST"])
def subscribe():
    email = request.form["email"]  # user email from form
    plan = request.form["plan"]

    # Generate OTP
    otp = str(random.randint(100000, 999999))
    session["otp"] = otp
    session["email"] = email

    subject = "Your OTP for Verification"
    body = f"{otp} is your OTP for login. Thanks for choosing the {plan} plan!"
    mail_text = f"Subject: {subject}\n\n{body}"

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(SENDER_EMAIL, PASSWORD)
            server.sendmail(SENDER_EMAIL, email, mail_text)

        return render_template("index.html", message="✅ OTP sent to your email. Please check your inbox.", error=None, step="verify")
    except Exception as e:
        return render_template("index.html", message=None, error=str(e), step="subscribe")

@app.route("/verify", methods=["POST"])
def verify():
    input_otp = request.form["otp"]

    if session.get("otp") == input_otp:
        return render_template("index.html", message="🎉 Verification successful!", error=None, step="done")
    else:
        return render_template("index.html", message=None, error="❌ Incorrect OTP. Try again.", step="verify")

if __name__ == "__main__":
    app.run(debug=True)
