# Morphology defects counter

# Packages
from gpiozero import button

# Button inputs 
global button_1, button_2, button_3, button_4, button_5, button_6, button_7
# Start
button_1 = button(11) #GPIO 11
# Head
button_2 = button(12) #GPIO 12
# Neck
button_3 = button(13) #GPIO 13
# Tail
button_4 = button(15) #GPIO 15
# Cytoplasm
button_5 = button(16) #GPIO 16
# Next 
button_6 = button(18) #GPIO 18
# Stop
button_7 = button(19) #GPIO 19


# Take input from electronic source 
def count():
    if button_1 is True:
        global head, neck, tail, cytoplasm, normal, abnormal
        head = 0
        neck = 0
        tail = 0
        cytoplasm = 0
        normal = 0
        abnormal = 0
        pass

        while button_7 is False:
            if button_2 is True:
                head += 1


            
            if button_3 is True:
                neck += 1


            
            if button_4 is True:
                tail += 1


            if button_5 is True:
                cytoplasm += 1


            if button_6 is True:
                normal +=1


            # Claculations 
            if button_2 | button_3 | button_4 | button_5 | button_6 == True :
                abnormal += 1

            if button_7 is True:
                TZI = (head + neck + tail + cytoplasm) / abnormal
                print(f'Normal = {normal} \n Head Defects = {head}\n Neck Defects = {neck}\n Tail Defects = {tail}\n Cytoplasmic Attachment = {cytoplasm}\n TZI is {TZI}')
    

    

import tkinter as tk
root = tk.Tk() # Creates the main application window
root.title("My Python Window")
# Add widgets here
root.mainloop() # Starts the event loop to keep the window open
