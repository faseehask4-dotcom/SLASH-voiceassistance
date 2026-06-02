import pyttsx3
import speech_recognition as sr
import wikipedia
import webbrowser
import os

engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)

    except Exception:
        speak("Please say that again")
        return "none"

    return query.lower()

if __name__ == "__main__":

    speak("Amigo Assistant Activated")
    speak("How can I help you")

    while True:

        query = take_command()

        if 'wikipedia' in query:
            speak("Searching Wikipedia")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")

        elif 'open google' in query:
            webbrowser.open("https://google.com")

        elif 'open github' in query:
            webbrowser.open("https://github.com")

        elif 'open spotify' in query:
            webbrowser.open("https://spotify.com")

        elif 'sleep' in query:
            speak("Goodbye")
            break