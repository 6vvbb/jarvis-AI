
import speech_recognition as sr
import pyttsx3
import openai
import datetime
import os

openai.api_key = "Enter Your Key"

engine = pyttsx3.init()
engine.setProperty("rate", 174)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        return r.recognize_google(audio)
    except:
        return ""

speak("Hello Vishnu, I am Jarvis")

while True:
    command = listen().lower()

    if "time" in command:
        speak(datetime.datetime.now().strftime("%H:%M"))

    elif "open chrome" in command:
        os.system("open -a 'Google Chrome'")
        speak("Opening Chrome")

    elif "exit" in command:
        speak("Goodbye")
        break