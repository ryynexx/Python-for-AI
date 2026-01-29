from datetime import datetime as dt

def greeting():
    hour = dt.now().hour
    
    if hour in range(5,12):
        print("Good Morning")
    elif hour in range(12,17):
        print("Good Afternoon")
    else:
        print("Good Evening")