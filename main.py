
import requests
import smtplib
from email.message import EmailMessage

# -------- WEATHER PART --------
api_key = "bd5e378503939ddaee76f12ad7a97608"
city = "Nashik"

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

print("Getting weather data...")
res = requests.get(url)
data = res.json()

# Check if API worked
if res.status_code == 200:
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    # -------- FILE PART --------
    with open("weather.txt", "w") as file:
        file.write(f"City: {city}\n")
        file.write(f"Temperature: {temp} C\n")
        file.write(f"Weather: {desc}\n")

    print("File saved!")

    # -------- EMAIL PART --------
    msg = EmailMessage()
    msg["Subject"] = "Weather Report"
    msg["From"] = "misalrutuja89@gmail.com"
    msg["To"] = "anjalimisal84@gmail.com"

    with open("weather.txt", "r") as f:
        msg.set_content(f.read())

    print("Sending email...")

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login("misalrutuja89gmail.com", "Omsairam@123")  # use app password
    server.send_message(msg)
    server.quit()

    print("Email sent successfully!")

else:
    print("Error getting weather data")