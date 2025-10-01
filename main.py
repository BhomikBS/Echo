import speech_recognition as sr
import webbrowser
import pyttsx3     
import musicLibrary
import requests

gemini_api = "AIzaSyChBzegX4QtWktsNyNqF8PIoCbcvzUBbvk"   #(singlabhomik@gmail.com)
newsapi = "acabeaf562db43f8b292b9e6f44cfe97"  

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def ask_and_speak_gemini(prompt):
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key={gemini_api}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    try:
        response = requests.post(url, json=payload)
        text = response.json()['candidates'][0]['content']['parts'][0]['text']
    except Exception as e:
        print("Gemini API error:", e)
        text = "Sorry, I couldn't get a response from Gemini."
    speak(text)

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")

    elif "news" in c or "headlines" in c:
        speak("Fetching the latest news for you...")
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles[:5]:
                speak(article['title'])
        else:
            speak("Sorry, I could not fetch the news right now.")

    elif c.startswith("play"):
        song = c.split(" ")[1]
        link = musicLibrary.music.get(song)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, I couldn't find that song in your music library.")

    else:
        speak("Let me find that out for you.")
        reply = ask_and_speak_gemini(c)
        speak(reply)

if __name__ == "__main__":
    speak("Initializing Echo...")
    while True:
        r = sr.Recognizer()
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=10, phrase_time_limit=10)
            word = r.recognize_google(audio)
            if "echo" in word.lower():
                speak("Ya")
                with sr.Microphone() as source:
                    print("Echo Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print("You said:", command)

                processCommand(command)

        except Exception as e:
            print("error; {0}".format(e))
