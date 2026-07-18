INTENTS = {
    "add_task" : [
        "remind me to",
        "remind me",
        "remember",
        "add",
        "save",
    ],

    "delete_task" : [
        "delete",
        "remove"
    ],
    
    "show_tasks" : [
        "show tasks"
    ],

    "see_task" : [
        "tell me",
        "what is",
        "show task",
        "what task"
    ],

    "mark_task" :[
        "mark",
        "complete",
        "completed",
        "update",
        "as",
        "to"
    ]
}
WEATHER_WORDS = [
    "what",
    "is",
    "current",
    "weather",
    "the",
    "how",
    "in",
    "please",
]

def parse(C):
    for intent,words in INTENTS.items() :
        for word in words :
            if word in C:
                task = C.replace(word,"").strip()
                return intent , task
    
    else :
        return "unknown", ""
           
    