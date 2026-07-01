import speech_recognition as sr # module for speech recognition (imported as sr in shortform )
import webbrowser # built in provided by pyhton
import pyttsx3 # python text to speech used when text to speech required 
import musiclibrary
import siteslibrary
import news

r = sr.Recognizer() # need to initialize recogniser to recognise speech
engine = pyttsx3.init()

def speak (text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    C = c.lower()
    if C == "sleep":
        print("going to sleep")
        return False
    
    elif "continue harry" in C:
        webbrowser.open ("https://youtu.be/UrsmFxEIp5k?t=35253")
        return True
    
    elif C.startswith("play"):
        song = " ".join(C.split()[1:])
        if song not in musiclibrary.songs :
            print("sorry, i dont know that song")
            return True
        link = musiclibrary.songs[song]
        webbrowser.open(link)
        return True
    
    elif C.startswith("open"):
        site = " ".join(C.split()[1:])
        if site not in siteslibrary.sites :
            print("sorry , i dont know that site")
            return True
        link = siteslibrary.sites[site]
        webbrowser.open(link)
        return True

    elif "news" in C :
            news.get_news()
            return True
    else :
        
        print("sorry, i couldnt understand")
        return True
       
  
if __name__ == "__main__" : # checks if its running on main file or imported
    print("initializing jarvis")
    keep_running = True
    while True: # loop so jarvis can keep running as long as its called 
        
        print("recognising......")

        try:

            #take audio ffrom microphone
            with sr.Microphone() as source :
                print("listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=2)
            word = r.recognize_google(audio)
            #listen for wake command jarvis
            if word.lower() == "jarvis":
                print("speaking")
                speak("ya tejas")
                print("finidhed speaking")
                #listen for command 
                with sr.Microphone () as source :
                    print("Jarvis active")
                    audio = r.listen (source)
                    command = r.recognize_google(audio)
                    print("Command:", repr(command))
                    keep_running = processcommand(command)
            
            if not keep_running:
                break

        except Exception as e:
            print(e)
        
        