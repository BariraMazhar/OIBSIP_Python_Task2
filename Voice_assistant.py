import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import wikipedia



def speak(text):
    print("Assistant: ", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You said ", command)
        return command.lower()
    except:
        speak("Sorry, I did not understand.")
        return ""    


def run_assistant():
    speak("Salaam ! I am your personal voice assistant Yaawor !You can say 'Goodbye' or 'bye' to close the conversation.")
    
    while True:
        command = listen()
            
        if("hello" in command or "hai" in command):
            speak("Salaam ! This is Yaawar, Your voice assistant.")
        elif("time" in command or "date" in command):
            now = datetime.datetime.now()
            if("date" in command and "time" in command):
                current_time = now.strftime("%H:%M")
                current_date = now.strftime("%D")
                speak(f"The time now is {current_time} and Today's date is {current_date}" )
            elif("date" in command):
                current_date = now.strftime("%D")
                speak(f"Today's date is {current_date}")
            elif("time" in command):
                current_time = now.strftime("%H:%M")
                speak(f"The Time now is {current_time}")
        elif("wikipedia" in command):
            speak("What you want to search on wikipedia ?")
            query = listen()
            
            if query != "":
                try:
                    result = wikipedia.summary(query, sentences=4)
                    speak(result)
                except:
                    speak("could not find this on wikipedia.")
        elif("search" in command):
            speak("Speak what you want to search: ")
            query = listen()
            
            if query != "":
                webbrowser.open(f"https://www.google.com/search?q={query}")
                speak("Searching for " + query)
                
        elif("goodbye" in command or "bye" in command):
            speak("Goodbye !")
            break
        else:
            speak("I don't know how to respond to that yet")
        
run_assistant()