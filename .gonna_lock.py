#!/usr/bin/python3
import subprocess
import time
notified=False
gonna_lock=60000
while True:
    xssstate_cmd=subprocess.check_output(["xssstate","-t"],text=True)
    print(xssstate_cmd.strip())
    
    if int(xssstate_cmd.strip())<=gonna_lock and notified==False:
    #subprocess.check_output("xssstate -t",shell=True)
        subprocess.check_output("notify-send \"未偵測到輸入將於1分鐘後鎖屏\" \"No input detected screen will be locked in 1 minute\"",shell=True)
        notified=True
    elif int(xssstate_cmd.strip())>=gonna_lock:
        if notified==True:
            notified=False
    time.sleep(1)
    

