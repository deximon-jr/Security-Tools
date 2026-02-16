import smtplib
import time
import sys
import os

SMTP_SERVER = "192.168.122.102"
SMTP_PORT = 25

# -----------------------------
# قراءة المسار من الـ arguments
# -----------------------------
if len(sys.argv) != 2:
    print(f"Usage: python3 {sys.argv[0]} <wordlist>")
    sys.exit(1)

wordlist_path = sys.argv[1]

if not os.path.isfile(wordlist_path):
    print("[-] File not found!")
    sys.exit(1)


valid_users = []

def connect():
    return smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=10)


print(f"[+] Loading wordlist: {wordlist_path}")

with open(wordlist_path) as f:
    users = [u.strip() for u in f]

server = connect()

for user in users:
    try:
        code, msg = server.verify(user)

        if code in [250, 252]:
            print(f"[VALID] {user}")
            valid_users.append(user)

        time.sleep(0.3)

    except:
        print("[!] Reconnecting...")
        server = connect()

server.quit()

with open("smtp_valid_users.txt", "w") as f:
    for u in valid_users:
        f.write(u + "\n")

print("\n **Done. Results saved to smtp_valid_users.txt")
