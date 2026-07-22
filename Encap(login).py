import random
import time

class Insta:
    def __init__(self, name, username, password):
        self.name = name
        self.username = username
        self._password = password
        self._otp = None
        self._otp_time = None
c:\Users\Admin\Desktop\LinkCode_Project\inventory.py
    def login(self, username, password):
        if self.username == username and self._password == password:
            print("Login Successful")
            self._otp = random.randint(100000, 999999)
            self._otp_time = time.time()
            print("OTP Sent:", self._otp)
        else:
            print("Invalid Credentials")

    def verify_otp(self):
        u_otp = int(input("Enter OTP: "))

        current_time = time.time()

        if current_time - self._otp_time > 30:
            print("OTP Expired!")
        elif u_otp == self._otp:
            print("OTP Matched. Login Complete!")
        else:
            print("OTP Not Matched!")


obj = Insta("John Doe", "johndoe", "password123")

obj.login("johndoe", "password123")
obj.verify_otp()