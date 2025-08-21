
import os
import xlrd
import pandas as pd
from pydub import AudioSegment
from gtts import gTTS
import pyttsx3


"""def textToSpeech(text, filename):
    mytext = str(text)
    language = 'en'
    myobj = gTTS(text=mytext, lang=language, slow=False )
    myobj.save(filename)"""
def textToSpeech(text, filename):
    mytext = str(text)
    language = 'en'
    myobj = gTTS(text=mytext, lang=language, slow=False )
    myobj.save(filename)


# This function returns pydubs audio segment
def mergeAudios(audios):
    combined = AudioSegment.empty()
    for audio in audios:
        combined += AudioSegment.from_mp3(audio)
    return combined

def generateSkeleton():
    audio = AudioSegment.from_mp3("totalaudio3.mp3")
    starting = AudioSegment.from_mp3("starting.mp3")
    a = 2000
    b=5607
    audioprocessed = starting[a:b]
    audioprocessed.export("0_Attention.mp3" , format ="mp3")
    # 1 -attention generate
    start = 0
    finish = 5976
    audioProcessed = audio[start:finish]
    audioProcessed.export("1_Attention.mp3", format="mp3")

    # 2 department name name

    # 3 - presents
    start = 6537
    finish = 7149
    audioProcessed = audio[start:finish]
    audioProcessed.export("3_Attention.mp3", format="mp3")

   # 4 generate department name
   
    # 5 - Generate is going to conduct from
    start = 7424
    finish = 9000
    audioProcessed = audio[start:finish]
    audioProcessed.export("5_Attention.mp3", format="mp3")

    # 6 time

    # 7 - at the venue
    start = 9500
    finish = 10200
    audioProcessed = audio[start:finish]
    audioProcessed.export("7_Attention.mp3", format="mp3")
#8 venue name
   
    # 9-requesting
    start =10352
    finish = 14900
    audioProcessed = audio[start:finish]
    audioProcessed.export("9_Attention.mp3", format="mp3")



def generateAnnouncement(filename):
    df = pd.read_excel(filename)
    print(df)
    for index, item in df.iterrows():
        # 2 - Generate department name
        textToSpeech(item['dept'], '2_Attention.mp3')
       
        # 4 - Generate event name
        textToSpeech(item['Event name'], '4_Attention.mp3')
       
        # 6 - Generate time
        textToSpeech(item['Time'], '6_Attention.mp3')
       

        # 8 - Generate venue
        textToSpeech(item['Venue'], '8_Attention.mp3')
       #textToSpeech(item['Venue'], '10_Attention.mp3')
        


        audios = [f"{i}_Attention.mp3" for i in range(0,10)]

        announcement = mergeAudios(audios)
        announcement.export(f"a_{item['Event name']}_{index+1}.mp3", format="mp3")


if __name__ == "__main__":
    print("Generating Skeleton...")
    generateSkeleton()
    print("Now Generating Announcement...")
    generateAnnouncement("Event_details.xlsx")
  

