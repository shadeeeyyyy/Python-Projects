from playsound import playsound
import time

CLEAR = "\033[23"
CLEAR_AND_RETURN = "\033[H"

def alarm(seconds):
    time_elapsed = 0
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1
        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60
        print(f"alarm will ring in {minutes_left:02d}:{seconds_left:02d}") #02d will make the digit as two didgit number with default zero for single digit.
    playsound("alarm.mp3")

user_minutes = int(input("Enter the minutes left for alarm: "))
user_seconds = int(input("enter the seconds left for alarm: "))

seconds = eval(f"{user_minutes} * 60 + {user_seconds}")
alarm(seconds)

