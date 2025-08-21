
import os
import xlrd
import pandas as pd
from pydub import AudioSegment
from gtts import gTTS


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



def generateAnnouncement(filename):
    df = pd.read_excel(filename)
    print(df)
    for index, item in df.iterrows():
        # 2 - Generate event name
        textToSpeech(item['Event name'], '2_Attention.mp3')

        # 4 - Generate department name
        textToSpeech(item['dept'], '4_Attention.mp3')

        # 6 - Generate time
        textToSpeech(item['Time'], '6_Attention.mp3')

        # 8 - Generate venue
        textToSpeech(item['Venue'], '8_Attention.mp3')
        textToSpeech(item['Venue'], '10_Attention.mp3')



        audios = [f"{i}_Attention.mp3" for i in range(0,11)]

        announcement = mergeAudios(audios)
        announcement.export(f"a_{item['Event name']}_{index+1}.mp3", format="mp3")


if __name__ == "__main__":
    print("Generating Skeleton...")
    generateSkeleton()
    print("Now Generating Announcement...")
    generateAnnouncement("Event_details.xlsx")
    

