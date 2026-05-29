import json
import os

USERS_FILE = 'data/users.json'

def load_users_file():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def save_users_file(data):
    os.makedirs('data', exist_ok=True)
    try:
        with open(USERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception:
        pass

def register_user(username, password, name, age, gender):
    username = username.strip().lower()
    if not username or not password or not name:
        return {"ok": False, "msg": "Username, password, and name are required."}
        
    users = load_users_file()
    if username in users:
        return {"ok": False, "msg": "Username already exists."}
        
    try:
        age_int = int(age)
    except ValueError:
        age_int = 25
        
    users[username] = {
        "password": password.strip(),
        "name": name.strip(),
        "age": age_int,
        "gender": gender.strip(),
        "chats": []
    }
    save_users_file(users)
    return {"ok": True, "msg": "Registration successful!", "user": users[username]}

def authenticate_user(username, password):
    username = username.strip().lower()
    users = load_users_file()
    if username in users and users[username]["password"] == password.strip():
        return users[username]
    return None

def link_chat_to_user(username, chat_num):
    if not username or not chat_num:
        return
    username = username.strip().lower()
    users = load_users_file()
    if username in users:
        chat_str = str(chat_num).strip()
        if chat_str not in users[username]["chats"]:
            users[username]["chats"].append(chat_str)
            save_users_file(users)

def get_user_chats(username):
    if not username:
        return []
    username = username.strip().lower()
    users = load_users_file()
    if username in users:
        return users[username].get("chats", [])
    return []
