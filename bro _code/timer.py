import time
timer_user = int(input("set the timer>"))
for i in range(timer_user, 0, -1):
    seconds = int(i % 60)
    minutes = int(i / 60) % 60
    hours = int(i / 3600) % 60
    print(f"{hours}:{minutes}:{seconds}")
    #print(i)
    time.sleep(1)

print("timers is up")
