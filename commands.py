from tts import speak # importes speak function from module tts 
import webbrowser # used to open sites using links 
import pywhatkit # used to open youtube and play related search result 
import siteslibrary 
import news as news # gets news from news module using api
from jokes import tell_joke # imported tell joke from jokes 
from parser import parse , INTENTS
from to_do import add_task ,see_task ,show_tasks ,remove_task ,complete_task , current_time , current_date
from parser import WEATHER_WORDS
from weather import get_weather

def processcommand(c):
    C = c.lower()
    # command to turn off jarvis
    if C == "sleep":
        speak("going to sleep")
        return False , True
    
    elif "continue harry" in C:
        webbrowser.open ("https://youtu.be/UrsmFxEIp5k?t=35253")
        return True , True
    
    elif C.startswith("play"):
        # finds relevant search and open first found result on youtube
        query = " ".join(C.split()[1:])
        pywhatkit.playonyt(query)
        return True , True
    
    elif C.startswith("open"):
        site = " ".join(C.split()[1:])
        if site not in siteslibrary.sites :
            speak("sorry , i dont know that site")
            return True , True
        link = siteslibrary.sites[site]
        webbrowser.open(link)
        return True , True

    elif "news" in C :
        headlines = news.get_news()
            
        if headlines:
            speak("Here are today's top headlines.")

            for headline in headlines:
                speak(headline)

        else:
            speak("Sorry, I couldn't fetch the news.")
        return True , True
    
    
    elif "joke"in C :
        joke = tell_joke()
        speak(joke)
        return True,True
    
    elif "current time" in C:
        currently_time = current_time()
        speak(currently_time)
        return True,True
    
    elif "today's date" in C :
        currently_date = current_date()
        speak(currently_date)
        return True,True
    
    elif "weather" in C :
        city = C
        for word in WEATHER_WORDS:
            city = city.replace(word, "")

        city = " ".join(city.split())
        if city =="":
            speak("please tell me city name")
            return True , True
        print(f"City = '{city}'")
        currently_weather = get_weather(city)
        speak(currently_weather)
        return True,True
    
    if  C :
        intent , task = parse(C)

        if intent.lower() == "add_task":
            message = add_task(task)
            speak(message)
            return True,True
        
        elif intent.lower() == "delete_task":
            message = remove_task(task)
            speak(message)
            return True,True

        elif intent.lower() == "see_task":
            message = see_task(task)
            speak(message)
            return True,True

        elif intent.lower() == "show_tasks":
            a = show_tasks()
            for task in a :
                if task["completed"] == True:
                    speak(f"{task['task']} is completed")
                
                elif task["completed"] == False:
                    speak(f"{task['task']} is remaining") 

            return True,True
            
        elif intent.lower() == "mark_task":
            print(f"Intent = {intent}")
            print(f"Task = '{task}'")
            message = complete_task(task)
            speak(message)
            return True,True

        else :
            return True , False

    else :
        return True , False
    