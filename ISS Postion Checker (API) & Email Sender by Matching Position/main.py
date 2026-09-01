import time
import requests
from datetime import datetime

# ---------------------------- Constants ------------------------------- #

MY_LAT = 51.507351 # Your latitude
MY_LANG = -0.127758 # Your longitude
MY_EMAIL = "yourEmail@gmail.com"
MY_KEY = "YOUR_SECRET_GOOGLE_KEY"
iss_latitude = 0.0
iss_longitude = 0.0

# ---------------------------- Getting ISS Current Position ------------------------------- #


def GET_ISS_COORDINATES():
    global iss_latitude,iss_longitude
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])


# ---------------------------- Check Your position is within +5 or -5 degrees of the ISS position ------------------------------- #


def matching_position():
    global iss_latitude,iss_longitude,MY_LAT,MY_LANG
    if MY_LANG -5 <= iss_longitude <= MY_LANG + 5 and MY_LAT - 5 <= iss_latitude <= MY_LAT + 5:
        return True


# ---------------------------- Checking For Night ------------------------------- #


def is_night():

    # --------- Configuring API Parameters ------------- #

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LANG,
        "formatted": 0,
    }

    # ---------- Getting My Coordinates, Sunrise & Sunset Times ----------- #

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    # --------- Getting Current Time ------------- #

    time_now = datetime.now().hour

    # ---------- Checking if it is Night! ----------- #

    if time_now >= sunset or time_now <= sunrise:
        return True


# ---------------------------- Send Email ------------------------------- #

def send_email():
    global MY_EMAIL,MY_KEY
    import smtplib
    with smtplib.SMTP("smtp.gmail.com",port=587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL,password=MY_KEY)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs="senderEmail@gmail.com",
                            msg=f"Subject:Look Up\n\nThe ISS is above you in the sky.")
# ---------------------------- MainLoop ------------------------------- #
while 2>0:
    #time.sleep(60)
    #GET_ISS_COORDINATES()
    #if matching_position() and is_night():
    if True:
        send_email()
        print("\nSent Successfully!")
        break
    else:
        print("\nNot Sent!!")
        break
