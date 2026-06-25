import socket
import threading
import json
import os

HOST = "0.0.0.0"
PORT = 5555

DB_FILE = "db.json"

def load_db():
    if os.path.exists(DB_FILE):
        return json.load(open(DB_FILE, "r"))
    return {
        "accounts": {"ABC": "1234"},
        "friends": {},
        "rooms": {
            "Genel": {"users": []},
            "Oyun": {"users": []}
        },
        "banned": []
    }

def save_db():
    json.dump(db, open(DB_FILE, "w"))

db = load_db()
clients = {}

def broadcast(room, msg):
    for u in db["rooms"][room]["users"]:
        if u in clients:
            try:
                clients[u].send(msg.encode())
            except:
                pass

def handle(conn):
    user = None
    current_room = None

    while True:
        try:
            data = conn.recv(1024).decode()
            if not data:
                break

            parts = data.split("|")

            # LOGIN
            if parts[0] == "LOGIN":
                u, p = parts[1], parts[2]

                if u in db["banned"]:
                    conn.send("BANNED".encode())
                    continue

                if u in db["accounts"] and db["accounts"][u] == p:
                    user = u
                    clients[user] = conn
                    db["friends"].setdefault(user, [])
                    conn.send("OK".encode())
                else:
                    conn.send("FAIL".encode())

            # JOIN ROOM
            elif parts[0] == "JOIN":
                room = parts[1]

                if current_room:
                    db["rooms"][current_room]["users"].remove(user)

                current_room = room
                db["rooms"][room]["users"].append(user)

                broadcast(room, f"SYSTEM|{user} joined")

            # CHAT
            elif parts[0] == "MSG":
                broadcast(current_room, f"{user}|{parts[1]}")

            # FRIEND
            elif parts[0] == "FRIEND":
                target = parts[1]

                db["friends"].setdefault(user, [])
                db["friends"].setdefault(target, [])

                db["friends"][user].append(target)
                db["friends"][target].append(user)

                save_db()

            # INVITE
            elif parts[0] == "INVITE":
                sender, target, room = parts[1], parts[2], parts[3]

                if target in clients:
                    clients[target].send(f"INVITE|{sender}|{room}".encode())

        except:
            break

    if user:
        if user in clients:
            del clients[user]

    conn.close()


server = socket.socket()
server.bind((HOST, PORT))
server.listen()

print("SERVER RUNNING")

while True:
    c, _ = server.accept()
    threading.Thread(target=handle, args=(c,)).start()
