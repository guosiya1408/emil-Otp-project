import smtplib
import random
import socket
socket.setdefaulttimeout(20)
socket.has_ipv6 = False
users = {
    "nazma": "1234",
    "admin": "admin123"
}
sender_email = "nazmashaik1408@gmail.com"       
sender_password = "ctis rocn jxqz odmc"   
smtp_server = "74.125.24.108"   
smtp_port = 587
def send_otp(receiver_email, otp):
    try:
        server = smtplib.SMTP(smtp_server, smtp_port, timeout=20)
        server.starttls()
        server.login(sender_email, sender_password)
        subject = "Your OTP Verification Code"
        message = f"Your OTP is: {otp}"
        email = f"Subject: {subject}\n\n{message}"
        server.sendmail(sender_email, receiver_email, email)
        server.quit()
        print("OTP sent successfully!")
    except Exception as e:
        print("Failed to send OTP")
        print("Error:", e)
def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    if username in users and users[username] == password:
        print("Login successful!")
        return True
    else:
        print("Invalid username or password!")
        return False
if login():
    receiver_email = input("Enter your Email to receive OTP: ")
    otp = random.randint(100000, 999999)
    send_otp(receiver_email, otp)
    user_otp = int(input("Enter OTP: "))
    if user_otp == otp:
        print("OTP Verified! Access Granted.")
    else:
        print("Invalid OTP! Access Denied.")
