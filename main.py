import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from google import genai

## we can use gtts or eleven labs for better text to speech and more controls nd speed. 
## these are paid alternatives though. 

recogniser = sr.Recognizer()    #will recognise when we give a voice input
engine = pyttsx3.init()           #initialized pyttsx
api_key= "df66f22564b049d89723e6ba43897525"

engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = genai.Client(api_key= "AIzaSyC_R97e6wDs_wC0D9fL-VXs0cOipQZrhok")
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=command + "explain within 5 lines. each line should be short, complete sentence")
    return(response.text)

    

def processCommand(c):
    print(c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open netflix" in c.lower():
        webbrowser.open("https://netflix.com")
    elif c.lower().startswith("play"):
        #song = c.lower().split(" ")[1]
        song = c.lower().removeprefix("play ")
        if(song in musicLibrary.music):
            link = musicLibrary.music[song]
            webbrowser.open(link)
        else:
            speak("sorry i could not find this song")
            print(f"could not find the song - {song}")
    elif c.lower().startswith("search") and c.lower().endswith("on google"):
        query= c.lower().removeprefix("search ").removesuffix("on google")
        webbrowser.open("https://google.com/search?q="+query)
    elif "news" in c.lower():
        speak("sending request for news")
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}")
        speak("request is back")
        if r.status_code == 200:
            #parse JSON response
            data= r.json()
            #extact the articles
            articles = data.get("articles",[])
            #print the articles
            print("articles speaking starts now.")
            speak("news articles i found are as follows")
            count=0
            for article in articles:
                title = article.get('title')
                if title:
                    print(title)
                    speak(title)
                    count+=1
                if count>5:
                    break

    else:
        #let openai handle the request
        output = aiProcess(c)
        speak(output)


if __name__=="__main__":
    
    speak("Initializing jarvis")
    #listen for the wake word jarvis
    while True:
        # obtain audio from the microphone
        r = sr.Recognizer()
       

        # recognize speech using Google
        
        try:    
            with sr.Microphone() as source: 
                print("Listening")
                audio = r.listen(source,timeout = 2, phrase_time_limit=1)
            print("recognising")
            word = r.recognize_google(audio)
            print(word)
            if word.lower() == "jarvis":  
                speak("yes sir")
                #listen for command 
                with sr.Microphone() as source:
                    print("jarvis active")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)
        except Exception as e:
            print(f"error = {e}")
