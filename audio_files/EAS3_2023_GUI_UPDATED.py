import tkinter as tk
from gtts import gTTS
import os
from pydub import AudioSegment
from pydub.playback import play
from playsound import playsound

# Create the main window
root = tk.Tk()

# Set the window size
root.geometry("500x300")

# Set the window title
root.title("Event Details")

# Define the background color
bg_color = "#EEE5E9"
root.geometry("500x300")
root.title("Event Details")
bg_color = "#EEE5E9"
root.configure(bg=bg_color)

# Set the background color
root.configure(bg=bg_color)
def mergeAudios(audios):
    combined = AudioSegment.empty()
    for audio in audios:
        combined += AudioSegment.from_mp3(audio)
    return combined





def textToSpeech(text, filename):
    mytext = str(text)
    language = 'en'
    myobj = gTTS(text=mytext, lang=language, slow=False )
    myobj.save(filename)

# Define a function to handle the submit button click
def submit_event_details():
    event_name = event_name_input.get()
    department_name = department_name_input.get()
    timings = timings_input.get()
    venue = venue_input.get()
    print("Event Name:", event_name)
    print("Department Name:", department_name)
    print("Timings:", timings)
    print("Venue:", venue)
    event_name = event_name_input.get()
    department_name = department_name_input.get()
    timings = timings_input.get()
    venue = venue_input.get()  
    textToSpeech(event_name, '2_Attention.mp3')
    textToSpeech(department_name, '4_Attention.mp3')
    textToSpeech(timings, '6_Attention.mp3')
    textToSpeech(venue, '8_Attention.mp3')
    textToSpeech(venue, '10_Attention.mp3')
   
    def generateAnnouncement():
   


        audios = [f"{i}_Attention.mp3" for i in range(0,11)]

        announcement = mergeAudios(audios)
        announcement.export(f"a_{event_name}.mp3", format="mp3")
    
        
        
    def generateSkeleton():
        audio = AudioSegment.from_mp3("totalaudio.mp3")
        starting = AudioSegment.from_mp3("starting.mp3")
        a = 2000
        b=5607
        audioprocessed = starting[a:b]
        audioprocessed.export("0_Attention.mp3" , format ="mp3")
        # 1 -attention generate
        start = 14000
        finish = 20000
        audioProcessed = audio[start:finish]
        audioProcessed.export("1_Attention.mp3", format="mp3")

        # 2 event name

        # 3 - The event by
        start = 500
        finish = 2000
        audioProcessed = audio[start:finish]
        audioProcessed.export("3_Attention.mp3", format="mp3")

       # 4 generate department name
   
        # 5 - Generate is going to conduct from
        start = 2580
        finish = 4892
        audioProcessed = audio[start:finish]
        audioProcessed.export("5_Attention.mp3", format="mp3")

        # 6 time

        # 7 - the venue
        start = 5500
        finish = 6300
        audioProcessed = audio[start:finish]
        audioProcessed.export("7_Attention.mp3", format="mp3")
        #8 venue name
   
        # 9-requesting
        start =7700
        finish = 11600
        audioProcessed = audio[start:finish]
        audioProcessed.export("9_Attention.mp3", format="mp3")

    generateSkeleton()
    generateAnnouncement()


 

# Create the event name input field
event_name_label = tk.Label(root, text="Event Name:", bg=bg_color, fg="#333333", font=("Arial", 12))
event_name_label.grid(row=0, column=0, padx=5, pady=5)
event_name_input = tk.Entry(root, width=30, font=("Arial", 12))
event_name_input.grid(row=0, column=1, padx=5, pady=5)

# Create the department name input field
department_name_label = tk.Label(root, text="Department Name:", bg=bg_color, fg="#333333", font=("Arial", 12))
department_name_label.grid(row=1, column=0, padx=5, pady=5)
department_name_input = tk.Entry(root, width=30, font=("Arial", 12))
department_name_input.grid(row=1, column=1, padx=5, pady=5)

# Create the timings input field
timings_label = tk.Label(root, text="Timings:", bg=bg_color, fg="#333333", font=("Arial", 12))
timings_label.grid(row=2, column=0, padx=5, pady=5)
timings_input = tk.Entry(root, width=30, font=("Arial", 12))
timings_input.grid(row=2, column=1, padx=5, pady=5)

# Create the venue input field
venue_label = tk.Label(root, text="Venue:", bg=bg_color, fg="#333333", font=("Arial", 12))
venue_label.grid(row=3, column=0, padx=5, pady=5)
venue_input = tk.Entry(root, width=30, font=("Arial", 12))
venue_input.grid(row=3, column=1, padx=5, pady=5)

# Create the submit button
submit_button = tk.Button(root, text="Submit", bg="#333333", fg="white", font=("Arial", 12), command=submit_event_details)
submit_button.grid(row=4, column=1, padx=5, pady=15)

def play_music():
        event_name = event_name_input.get()
        file=f"a_{event_name}.mp3"
        playsound(file)
play_button = tk.Button(root, text="Play", bg="#333333", fg="white", font=("Arial", 12), command=play_music)
play_button.grid(row=6, column=1, padx=5, pady=15)






root.mainloop()

print("Generating Skeleton...")

print("Now Generating Announcement...")

# Start the main loop
