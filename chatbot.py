import tkinter as tk
from tkinter import scrolledtext

# -------- CHATBOT LOGIC --------
def bot_reply(user_text):
    text = user_text.lower()

    if "hello" in text or "hi" in text:
        return "Hello! How can I help you today? 😊"

    elif "name" in text:
        return "I am your personal assistant ChatBot 🤖"

    elif "how are you" in text:
        return "I'm doing great! Thanks for asking 😊"

    elif "weather" in text:
        return "You can check weather in your Weather App project ⛅"

    elif "time" in text:
        from datetime import datetime
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    elif "bye" in text or "exit" in text:
        return "Goodbye! Have a wonderful day ❤️"

    else:
        return "I'm not sure about that, but I'm learning every day! 🤗"


# -------- SEND MESSAGE FUNCTION --------
def send_message():
    user_msg = entry.get().strip()
    if user_msg == "":
        return

    chat_window.config(state="normal")
    chat_window.insert(tk.END, "You: " + user_msg + "\n")
    chat_window.config(state="disabled")

    entry.delete(0, tk.END)

    # BOT reply
    reply = bot_reply(user_msg)
    chat_window.config(state="normal")
    chat_window.insert(tk.END, "Bot: " + reply + "\n\n")
    chat_window.config(state="disabled")

    chat_window.see(tk.END)


# -------- GUI --------
root = tk.Tk()
root.title("AI ChatBot")
root.geometry("450x550")
root.config(bg="#ECECEC")

title = tk.Label(root, text="AI ChatBot 🤖", font=("Arial", 20, "bold"), bg="#ECECEC")
title.pack(pady=10)

# Chat box
chat_window = scrolledtext.ScrolledText(root, width=50, height=20, font=("Arial", 12))
chat_window.pack(pady=10)
chat_window.config(state="disabled")

# Input box
entry = tk.Entry(root, font=("Arial", 14), width=30)
entry.pack(pady=10)

# Send button
send_btn = tk.Button(root, text="Send", font=("Arial", 14), width=10, command=send_message)
send_btn.pack()

# Enter key also sends message
root.bind('<Return>', lambda event: send_message())

root.mainloop()