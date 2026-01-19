import streamlit as st
from Frontend.res import (
    register_user,
    login_user,
    send_message,
    get_chat_history,
    delete_chat_history
)

st.set_page_config(page_title="Chatbot App", layout="centered")

# ---------------- Session State ---------------- #
if "token" not in st.session_state:
    st.session_state.token = None

if "page" not in st.session_state:
    st.session_state.page = "Login"

# ---------------- Sidebar ---------------- #
if st.session_state.token:
    st.sidebar.success("Logged in")
    page = st.sidebar.radio(
        "Navigation",
        ["Chat", "Chat History", "Logout"]
    )
else:
    page = st.sidebar.radio(
        "Navigation",
        ["Login", "Register"]
    )

# ---------------- Register ---------------- #
if page == "Register":
    st.title("📝 Register")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):
        res = register_user(username, password)
        if res.status_code == 200:
            st.success("User registered successfully!")
        else:
            st.error(res.json()["detail"])

# ---------------- Login ---------------- #
elif page == "Login":
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        res = login_user(username, password)
        if res.status_code == 200:
            st.session_state.token = res.json()["access_token"]
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid credentials")

# ---------------- Chat ---------------- #
elif page == "Chat":
    st.title("💬 Chatbot")

    user_input = st.text_input("Your message")

    if st.button("Send"):
        if not user_input.strip():
            st.warning("Message cannot be empty")
        else:
            res = send_message(st.session_state.token, user_input)
            if res.status_code == 200:
                data = res.json()
                st.markdown(f"**Bot:** {data['reply']}")
            else:
                st.error("Too Many Requests")

# ---------------- Chat History ---------------- #
elif page == "Chat History":
    st.title("📜 Chat History")

    if st.button("🔴 Clear All History"):
        delete_chat_history(st.session_state.token)
        st.success("Chat history deleted")

    res = get_chat_history(st.session_state.token)
    if res.status_code == 200:
        chats = res.json()
        for chat in chats:
            st.markdown(f"""
            **🧑 User:** {chat['user_message']}  
            **🤖 Bot:** {chat['bot_response']}  
            _{chat['created_at']}_  
            ---
            """)
    else:
        st.error("Failed to load history")

# ---------------- Logout ---------------- #
elif page == "Logout":
    st.session_state.token = None
    st.success("Logged out successfully")
    st.experimental_rerun()
