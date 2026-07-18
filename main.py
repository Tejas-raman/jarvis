import speech_recognition as sr # module for speech recognition (imported as sr in shortform )
from tts import speak 
from commands import processcommand 
import time
from ai import reply

r = sr.Recognizer() # need to initialize recogniser to recognise speech

prompt = '''
        do not use and markdowns 
        do not use italics and bolds 
        dont give any bullet points (unless asked)
'''
  
if __name__ == "__main__" : # checks if its running on main file or imported
    print("initializing jarvis")
    time.sleep(0.2)         
    
    keep_running = True
    
    while keep_running : # loop so jarvis can keep running as long as its called 
        
        print("recognising......")

        try:

            #take audio from microphone
            with sr.Microphone() as source :
                print("listening....")
                time.sleep(0.2)
                audio = r.listen(source, timeout=1, phrase_time_limit=6)
            word = r.recognize_google(audio)
            #listen for wake command jarvis
            
            if word.lower() == "jarvis":
                print("speaking")
                speak("ya tejas")
                speak("what can i do for you ")
                print("finidhed speaking")
                #listen for command 
                
                with sr.Microphone () as source :
                    print("Jarvis active")
                    audio = r.listen (source)
                    command = r.recognize_google(audio)
                    
                    print("Command:", repr(command))
                    keep_running,handled = processcommand(command)
                    if not handled :
                        answer = reply(f"{command},\n{prompt}")
                        speak(answer)
            
            if not keep_running:
                break

        except Exception as e:
            print(e)
        
        