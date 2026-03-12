from flask import Flask, render_template, request
import smtplib

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send():

    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    body = f"""
New message from portfolio

Name: {name}
Email: {email}
Message: {message}
"""

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    server.login("hanok7728@gmail.com", "fume hwne smpr msni")

    server.sendmail("hanok7728@gmail.com", "hanok7728@gmail.com", body)

    server.quit()

    return "Message Sent Successfully!"

if __name__ == "__main__":
    app.run(debug=True)