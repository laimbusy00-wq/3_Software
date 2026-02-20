from flask import Flask, request
import time
import html
import bcrypt

app = Flask(__name__)

USERS = {"admin": b"$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36JBQGhS9FcMZYtjZ-N5g7i"}
MAX_ATT = 5
BLOCK_T = 300
attempts = {}

def is_blocked(ip):
    if ip in attempts:
        cnt, start = attempts[ip]
        if cnt >= MAX_ATT and time.time() - start < BLOCK_T:
            return True
        elif cnt >= MAX_ATT:
            del attempts[ip]
    return False

def add_fail(ip):
    cnt, _ = attempts.get(ip, (0, 0))
    cnt += 1
    if cnt >= MAX_ATT:
        attempts[ip] = (cnt, time.time())
    else:
        attempts[ip] = (cnt, 0)

def reset(ip):
    if ip in attempts:
        del attempts[ip]

@app.route("/vulnerabilities/brute/")
def login():
    if request.args.get("Login") != "Login":
        return "<pre>Bad request.</pre>", 400

    ip = request.remote_addr
    if is_blocked(ip):
        return "<pre><br />Username and/or password incorrect.</pre>", 403

    user = request.args.get("username", "")
    pwd = request.args.get("password", "")
    stored = USERS.get(user)

    if stored and bcrypt.checkpw(pwd.encode(), stored):
        reset(ip)
        return f"<pre>Welcome to the protected area {html.escape(user)}</pre>"
    else:
        add_fail(ip)
        time.sleep(0.5)
        return "<pre><br />Username and/or password incorrect.</pre>", 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)