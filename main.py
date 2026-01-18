import speech_recognition as sr
from gtts import gTTS
import os
import time
import playsound

def speak(text):
    tts=gTTS(text=text, lang='ko') # 한국어 ko
    filename=r'C:\Users\owner\Documents\data\tts3.mp3'
    tts.save(filename)
    playsound.playsound(filename)
    
speak("""  
       
       , 
      외교안보특별보좌관을 신설해 장호진 안보실장을 내정했다.""")

 
