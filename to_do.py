import json 
from datetime import datetime

def current_time():
    hour = datetime.now().strftime("%I").lstrip("0")
    minutes = datetime.now().strftime("%M")
    period = datetime.now().strftime("%p")
    if minutes == "00":
        return f"its {hour} {period}"
    else:
        return f"its {hour} {minutes} {period}"

def current_date():
    day = datetime.now().strftime("%d").lstrip("0")
    weekday = datetime.now().strftime("%A")
    month = datetime.now().strftime("%B")
    year = datetime.now().strftime("%Y")

    return f"Today is {weekday}, {day} {month} {year}"


def add_task(task):
    
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    content = {
        "task" : task,
        "completed" : False,
        "created_at" : current_time,
        "completed_at" : None
    }
    try :
        with open("tasks.json","r") as f :
            tasks = json.load(f)
            tasks.append(content)
    except FileNotFoundError :
        return "file not in directory"
    
    try:
        with open("tasks.json","w") as f:
            json.dump(tasks , f , indent = 4 )
            return f"{task} added to list"
    
    except FileNotFoundError:
        return "file not found in directory"

def show_tasks():
    
    with open("tasks.json","r") as f :
        tasks = json.load(f)
        return tasks
    
def see_task(task_name):
    
    try:
        with open("tasks.json","r") as f :
            tasks = json.load(f)
            
            for task in tasks:
                if task["task"].lower() == task_name.lower():
                    if task["completed"] == True:
                        a = task["completed_at"]
                        return f"{task_name} was completed at {a} "
                    elif task["completed"] == False:
                        return f"{task_name} is still remaining"
                
        return "Task does not exist in list"
    
    except FileNotFoundError:
                return "File not found in directroy"
            

def remove_task(task_name):

    try :
        with open("tasks.json","r") as f :
            tasks = json.load(f)
            for task in tasks :
                if task["task"].lower() == task_name.lower():
                    tasks.remove(task)
                    
                    with open("tasks.json","w") as f :
                        json.dump(tasks, f , indent = 4 )
                        return f"{task_name} is removed from list"
        
        return "task not found"
    
    except FileNotFoundError:
        return "File not found in directory"
    
def complete_task(task_name):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    try :
        with open("tasks.json","r") as f :
            tasks = json.load(f)
            for task in tasks :
                if task["task"].lower() == task_name.lower() :
                    task["completed"] = True 
                    task["completed_at"] = current_time

                    with open("tasks.json","w") as f :
                        json.dump(tasks , f , indent = 4 )
                        return f"{task_name} marked as completed "
        
        return "task does not exist in list"
    
    except FileNotFoundError:
        return "file not found in directory"

    


