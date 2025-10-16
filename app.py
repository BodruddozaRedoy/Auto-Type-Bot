import pyautogui
import time
import tkinter as tk
from tkinter import scrolledtext
import random

# --- UI Setup ---
def start_typing():
    global text, wpm
    text = text_box.get("1.0", tk.END).strip()
    try:
        wpm = int(speed_entry.get())
    except ValueError:
        wpm = 100  # fallback if invalid input
    root.destroy()

def cancel_typing():
    global text
    text = ""   # empty so nothing will type
    root.destroy()

root = tk.Tk()
root.title("Typing Bot")

# Instruction label
label = tk.Label(root, text="Enter the text to type:", font=("Arial", 12))
label.pack(pady=5)

# Big text box for input
text_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=10, font=("Arial", 11))
text_box.pack(padx=10, pady=5)

# Speed input
speed_frame = tk.Frame(root)
speed_frame.pack(pady=5)

speed_label = tk.Label(speed_frame, text="Typing Speed (WPM):", font=("Arial", 12))
speed_label.grid(row=0, column=0, padx=5)

speed_entry = tk.Entry(speed_frame, width=10, font=("Arial", 12))
speed_entry.insert(0, "100")
speed_entry.grid(row=0, column=1, padx=5)

# Button frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# Start button
start_button = tk.Button(button_frame, text="Start Typing", command=start_typing,
                         font=("Arial", 12), bg="#4CAF50", fg="white", width=15)
start_button.grid(row=0, column=0, padx=5)

# Cancel button
cancel_button = tk.Button(button_frame, text="Cancel", command=cancel_typing,
                          font=("Arial", 12), bg="#f44336", fg="white", width=15)
cancel_button.grid(row=0, column=1, padx=5)

root.mainloop()

# --- Typing Logic ---
if text.strip():
    cps = (wpm * 5) / 60  # correct conversion from WPM to characters per second
    delay = 1 / cps

    pyautogui.PAUSE = 0

    print(f"Typing at {wpm} WPM ({cps:.2f} chars/sec). Starting in 3 seconds...")
    time.sleep(3)

    for char in text:
        pyautogui.typewrite(char)
        # Add small random variation for natural typing feel
        time.sleep(delay * random.uniform(0.8, 1.2))
