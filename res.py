import requests

BASE_URL = "http://localhost:8000"

def register_user(username, password):
    res = requests.post(
        f"{BASE_URL}/register",
        json={"username": username, "password": password}
    )
    return res

def login_user(username, password):
    res = requests.post(
        f"{BASE_URL}/login",
        data={"username": username, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    return res

def send_message(token, message):
    res = requests.post(
        f"{BASE_URL}/chat",
        json={"message": message},
        headers={"Authorization": f"Bearer {token}"}
    )
    return res

def get_chat_history(token):
    res = requests.get(
        f"{BASE_URL}/Chathistory",
        headers={"Authorization": f"Bearer {token}"}
    )
    return res

def delete_chat_history(token):
    res = requests.get(
        f"{BASE_URL}/chat/delete-all",
        headers={"Authorization": f"Bearer {token}"}
    )
    return res
