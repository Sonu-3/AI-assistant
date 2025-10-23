import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "25918e7a0eca43e180c9b9bb06017b62"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    speak(c)
    print(c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open spotify" in c.lower():
        webbrowser.open("https://spotify.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200: # raises an error if the request failed

            data = r.json()

            # The 'articles' list holds each news item
            for article in data.get("articles", []):
                print(article["title"])
                speak(article["title"])


if __name__ == "__main__":
    speak("Initializig Ultron.....")

    while True:
        # Listen for the wake word Jarvis
        # obtain audio from the microphone
        r = sr.Recognizer()
        print("recognizing....")   

        # recognize speech using Google
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if (word.lower() == "jarvis"):
                speak("Ya")
                print("Ya")
                # Listen for command
                with sr.Microphone() as source:
                    speak("Ultron Active...")
                    print("Ultron Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    

                    processCommand(command)

        except sr.UnknownValueError:
            print("Ultron could not understand your voice")
        except Exception as e:
            print("Ultron error; {0}".format(e))
