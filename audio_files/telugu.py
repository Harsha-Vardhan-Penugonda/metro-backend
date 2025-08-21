import tkinter as tk
from tkinter import ttk
from gtts import gTTS
import os
from playsound import playsound

# Event names
event_names = ["చిత్రలేఖనం", "తెలుగు పద్యం", "తెలుగులోనే మాట్లాడదాం", "వక్తృత్వం", "జానపద నృత్యం", "జనరల్ క్విజ్", "కథా విశ్లేషణ", "శాస్త్రీయ సంగీతం", "ఏకపాత్రాభినయం", "కథ చెబుతా వింటారా", "ముఖాభినయం", "లఘు చిత్ర విశ్లేషణ", "సాంప్రదాయ వేషధారణ"]

# Levels
levels = ["Junior", "SubJunior", "Senior"]

# Timings
timings = [f"{hour}:{minute:02d}AM" for hour in range(9, 12) for minute in [0, 30]] + [f"{hour}:{minute:02d}PM" for hour in range(12, 5) for minute in [0, 30]]
timings.append("4:00PM")

# Venues
venues = [f"వేదిక నెంబర్ {i}" for i in range(1, 21)]

# Function to generate announcement
def generate_announcement():
    event = event_var.get()
    level = level_var.get()
    time = time_var.get()
    venue = venue_var.get()
    announcement = f"VVIT బాలోత్సవ్, 2024. దయచేసి వినండి, {event}, {level} విభాగం, {venue} వద్ద, {time} ,కు ప్రారంభం కానుంది. రిజిస్టర్ చేసుకున్న విద్యార్థులందరూ,{venue},వద్దకు రాగలరు."

    tts = gTTS(text=announcement, lang='te')
    tts.save("announcement.mp3")
    playsound("announcement.mp3")
    os.remove("announcement.mp3")
def generate_announcement2():
    event = event_var.get()
    level = level_var.get()
    time = time_var.get()
    venue = venue_var.get()
    announcement = f"VVIT బాలోత్సవ్, 2024. దయచేసి వినండి, {event}, {level} విభాగం, {venue} వద్ద, {time} ,కు ప్రారంభం కానుంది. రిజిస్టర్ చేసుకున్న విద్యార్థులందరూ,{venue},వద్దకు రాగలరు."

    tts = gTTS(text=announcement, lang='te')
    tts.save("announcement.mp3")
    playsound("announcement.mp3")
    os.remove("announcement.mp3")

# Function to handle generating a new announcement
def generate_another_announcement():
    generate_announcement()
def generate_3rd_announcement():
    generate_announcement2()

# GUI setup
root = tk.Tk()
root.title("Announcement Generator")

# Event selection
event_label = tk.Label(root, text="Event Name:")
event_label.grid(row=0, column=0, padx=10, pady=10)
event_var = tk.StringVar(value=event_names[0])
event_menu = ttk.Combobox(root, textvariable=event_var, values=event_names, state="readonly")
event_menu.grid(row=0, column=1, padx=10, pady=10)

# Level selection
level_label = tk.Label(root, text="Level:")
level_label.grid(row=1, column=0, padx=10, pady=10)
level_var = tk.StringVar(value=levels[0])
level_menu = ttk.Combobox(root, textvariable=level_var, values=levels, state="readonly")
level_menu.grid(row=1, column=1, padx=10, pady=10)

# Time selection
time_label = tk.Label(root, text="Time:")
time_label.grid(row=2, column=0, padx=10, pady=10)
time_var = tk.StringVar(value=timings[0])
time_menu = ttk.Combobox(root, textvariable=time_var, values=timings, state="readonly")
time_menu.grid(row=2, column=1, padx=10, pady=10)

# Venue selection
venue_label = tk.Label(root, text="Venue:")
venue_label.grid(row=3, column=0, padx=10, pady=10)
venue_var = tk.StringVar(value=venues[0])
venue_menu = ttk.Combobox(root, textvariable=venue_var, values=venues, state="readonly")
venue_menu.grid(row=3, column=1, padx=10, pady=10)

# Generate button
generate_button = tk.Button(root, text="Generate Announcement", command=generate_announcement)
generate_button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

# Generate another announcement button
generate_another_button = tk.Button(root, text="Generate Another Announcement", command=generate_another_announcement)
generate_another_button.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

# Start the GUI
root.mainloop()
