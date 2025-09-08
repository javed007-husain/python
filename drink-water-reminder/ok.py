import time
from plyer import notification

while True:
    print("🥵 Please sip some water!")

    notification.notify(
        title="Please drink some water! 💧",
        message="You need to drink some water 💦",  
        timeout=5  # how long the notification shows on screen
    )

    time.sleep(60*60)  # remind every 1 hour
