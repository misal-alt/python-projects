import requests
import smtplib
import random
from email.message import EmailMessage

def send_otp(receiver_email):
    otp = str(random.randint(123456,654321))  

    sender_email="misalrutuja89@gmail.com"
    app_password="fxprxrgubziyzvcd"

    msg =EmailMessage()
    msg['Subject'] ="Your OTP Code"
    msg['From'] =sender_email
    msg['To'] =input("Enter receiver email: ")
    msg.set_content(f"Your OTP is: {otp}. It is valid for 5 minutes.")

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)
            print(f"OTP successfully sent to {receiver_email}!")
            return otp
    except Exception as e:
        print(f"Error: {e}")
        return None

user_email = input("Enter your email:")
sent_otp = send_otp(user_email)

if sent_otp:
    user_input = input("Enter the OTP you received: ")
    if user_input==sent_otp:
        print("Verification Successful!")
    else:
        print("Invalid OTP.")