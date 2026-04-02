import tkinter as tk
import requests
import json
import threading
import os
import sys

# ── Config ────────────────────────────────────────────────────────────────────
MODEL = "llama3.2"

# ── Window ────────────────────────────────────────────────────────────────────
window = tk.Tk()

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)

window.iconbitmap(resource_path("icon.ico"))

window.title("Ollama Chat")
window.geometry("600x700")
window.configure(bg="white")

# ── Title ─────────────────────────────────────────────────────────────────────
title = tk.Label(window, text="Ollama Chat", font=("Arial", 18, "bold"), bg="white")
title.pack(pady=10)

# ── Chat display ──────────────────────────────────────────────────────────────
chat_frame = tk.Frame(window, bg="white")
chat_frame.pack(fill="both", expand=True, padx=10)

chat_box = tk.Text(
    chat_frame, font=("Arial", 11), bg="#f9f9f9",
    wrap="word", state="disabled", relief="flat"
)
chat_box.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(chat_frame, command=chat_box.yview)
chat_box.configure(yscrollcommand=scrollbar.set)

# ── Input area ────────────────────────────────────────────────────────────────
input_frame = tk.Frame(window, bg="white")
input_frame.pack(fill="x", padx=10, pady=10)

input_box = tk.Entry(input_frame, font=("Arial", 12), relief="solid", borderwidth=1)
input_box.pack(side="left", fill="x", expand=True, ipady=8)

send_btn = tk.Button(
    input_frame, text="Send", font=("Arial", 11, "bold"),
    bg="#6aaa64", fg="white", relief="flat", padx=15,
    command=lambda: send_message()
)
send_btn.pack(side="left", padx=5)

# ── Chat logic ────────────────────────────────────────────────────────────────
def append_message(sender, message, color):
    chat_box.configure(state="normal")
    chat_box.insert("end", f"{sender}\n", ("sender",))
    chat_box.insert("end", f"{message}\n\n")
    chat_box.tag_config("sender", font=("Arial", 10, "bold"), foreground=color)
    chat_box.configure(state="disabled")
    chat_box.see("end")

def send_message():
    msg = input_box.get().strip()
    if not msg:
        return
    input_box.delete(0, "end")
    append_message("You", msg, "#4a90d9")
    send_btn.config(state="disabled")
    threading.Thread(target=get_response, args=(msg,), daemon=True).start()

def get_response(prompt):
    try:
        append_message("Ollama", "...", "#888")
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": MODEL, "prompt": prompt, "stream": False}
        )
        data = response.json()
        reply = data.get("response", "No response.")

        chat_box.configure(state="normal")
        # Remove the "..." placeholder
        chat_box.delete("end-4l", "end-1l")
        chat_box.configure(state="disabled")

        append_message("Ollama", reply, "#e67e22")
    except Exception as e:
        append_message("Error", str(e), "red")
    finally:
        send_btn.config(state="normal")

# ── Enter key to send ─────────────────────────────────────────────────────────
window.bind("<Return>", lambda e: send_message())

window.mainloop()