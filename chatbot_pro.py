import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import json
import os
import time

# ------------------------------------
# VOICE ENGINE SETUP
# ------------------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()


# ------------------------------------
# LOAD & SAVE CHAT HISTORY
# ------------------------------------
HISTORY_FILE = "chat_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)


chat_history = load_history()


# ------------------------------------
# BOT LOGIC
# ------------------------------------
def bot_reply(user_text):
    text = user_text.lower()

    if "hello" in text or "hi" in text:
        return "Hello! How can I help you today? 😊"

    elif "name" in text:
        return "I am your upgraded AI assistant! 🤖"

    elif "how are you" in text:
        return "I'm doing great! Thanks for asking 😊"

    elif "weather" in text:
        return "You can check weather in your Weather App project ⛅"

    elif "time" in text:
        from datetime import datetime
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    elif "your creator" in text:
        return "I was created by Deekshitha, who is an amazing developer! 💙"

    elif "bye" in text or "exit" in text:
        return "Goodbye! See you soon ❤️"

    else:
        return "Hmm... I'm not sure about that, but I am learning every day! 🤗"


# ------------------------------------
# TYPING EFFECT
# ------------------------------------
def typing_effect(message):
    chat_box.config(state="normal")
    chat_box.insert(tk.END, "Bot: ")
    chat_box.update()

    for ch in message:
        chat_box.insert(tk.END, ch)
        chat_box.update()
        time.sleep(0.02)

    chat_box.insert(tk.END, "\n\n")
    chat_box.config(state="disabled")
    chat_box.see(tk.END)


# ------------------------------------
# SEND MESSAGE
# ------------------------------------
def send_message():
    user_msg = entry.get().strip()
    if user_msg == "":
        return

    chat_box.config(state="normal")
    chat_box.insert(tk.END, "You: " + user_msg + "\n")
    chat_box.config(state="disabled")
    chat_box.see(tk.END)

    entry.delete(0, tk.END)

    reply = bot_reply(user_msg)

    typing_effect(reply)
    speak(reply)

    chat_history.append({"user": user_msg, "bot": reply})
    save_history(chat_history)


# ------------------------------------
# VOICE INPUT
# ------------------------------------
def voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            entry.delete(0, tk.END)
            entry.insert(0, text)
        except Exception:
            speak("Sorry, I didn't catch that.")


# ------------------------------------
# TOGGLE DARK MODE
# ------------------------------------
dark_mode = False

def toggle_dark_mode():
    global dark_mode
    dark_mode = not dark_mode

    bg = "#1e1e1e" if dark_mode else "#ECECEC"
    fg = "white" if dark_mode else "black"

    root.config(bg=bg)
    title.config(bg=bg, fg=fg)
    entry.config(bg="white", fg="black")
    chat_box.config(bg="#2b2b2b" if dark_mode else "white", fg="white" if dark_mode else "black")


# ------------------------------------
# GUI DESIGN
# ------------------------------------
root = tk.Tk()
root.title("AI ChatBot Pro")
root.geometry("480x620")
root.config(bg="#ECECEC")

title = tk.Label(root, text="AI ChatBot Pro 🤖", font=("Arial", 20, "bold"), bg="#ECECEC")
title.pack(pady=10)

chat_box = scrolledtext.ScrolledText(root, width=55, height=22, font=("Arial", 12))
chat_box.pack(padx=10)
chat_box.config(state="disabled")

# Load chat history
chat_box.config(state="normal")
for chat in chat_history:
    chat_box.insert(tk.END, f"You: {chat['user']}\n")
    chat_box.insert(tk.END, f"Bot: {chat['bot']}\n\n")
chat_box.config(state="disabled")

entry = tk.Entry(root, font=("Arial", 14), width=30)
entry.pack(pady=10)

send_button = tk.Button(root, text="Send", font=("Arial", 14), width=10, command=send_message)
send_button.pack()

voice_button = tk.Button(root, text="🎤 Voice", font=("Arial", 14), width=10, command=voice_input)
voice_button.pack(pady=5)

dark_button = tk.Button(root, text="🌙 Dark Mode", font=("Arial", 12), command=toggle_dark_mode)
dark_button.pack(pady=5)

root.bind('<Return>', lambda event: send_message())

root.mainloop()