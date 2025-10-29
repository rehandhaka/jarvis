import pyttsx3
from pyttsx3 import speak
engine = pyttsx3.init()
engine.say("hello")
engine.runAndWait()
pyttsx3.speak("second hello")
engine.runAndWait()