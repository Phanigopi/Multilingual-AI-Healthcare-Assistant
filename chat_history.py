import json
import os

CHAT_HISTORY_FILE = 'data/chat_history.json'

def load_chat_history_file():
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {"next_chat_num": 1001, "chats": {}}

def save_chat_history_file(data):
    os.makedirs('data', exist_ok=True)
    try:
        with open(CHAT_HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception:
        pass

def get_chat_history(chat_num):
    data = load_chat_history_file()
    chat_key = str(chat_num).strip()
    if chat_key in data["chats"]:
        return data["chats"][chat_key]["messages"]
    return None

def get_chat_num_by_session_id(session_id):
    data = load_chat_history_file()
    # Check if this session already has an associated chat number
    for c_num, c_data in data["chats"].items():
        if c_data.get("session_id") == session_id:
            return c_num
            
    # If not, assign a new chat number
    new_num = str(data.get("next_chat_num", 1001))
    data["chats"][new_num] = {
        "session_id": session_id,
        "messages": []
    }
    data["next_chat_num"] = int(new_num) + 1
    save_chat_history_file(data)
    return new_num

def save_chat_message(chat_num, role, text):
    if not chat_num:
        return
    data = load_chat_history_file()
    chat_key = str(chat_num).strip()
    if chat_key not in data["chats"]:
        data["chats"][chat_key] = {
            "session_id": "",
            "messages": []
        }
    data["chats"][chat_key]["messages"].append({
        "role": role,
        "text": text
    })
    save_chat_history_file(data)

def save_chat_session_state(chat_num, session_id, symptoms, predictions, severity, step, season):
    if not chat_num:
        return
    data = load_chat_history_file()
    chat_key = str(chat_num).strip()
    if chat_key not in data["chats"]:
        data["chats"][chat_key] = {
            "session_id": session_id,
            "messages": []
        }
    data["chats"][chat_key]["session_id"] = session_id
    data["chats"][chat_key]["symptoms"] = symptoms
    data["chats"][chat_key]["predictions"] = predictions
    data["chats"][chat_key]["severity"] = severity
    data["chats"][chat_key]["step"] = step
    data["chats"][chat_key]["season"] = season
    save_chat_history_file(data)
