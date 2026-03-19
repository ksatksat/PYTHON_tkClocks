import tkinter as tk
import time
from datetime import datetime #Folder: tkinterClock | File: clock.py
from tkinter import font # for custom font style
class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock")
        self.root.geometry("900x200")#300, 100
        self.root.resizable(False, False)
        #for custom font style, Pixelify Sans was downloaded from google fonts and .ttf file was installed into OS
        custom_font = font.Font(family="Pixelify Sans", size=80)
        # Label to display time
        self.time_label = tk.Label(
            self.root,
            font=custom_font,#("Helvetica", 80),
            bg="black",#black
            fg="green"#cyan
        )
        self.time_label.pack(fill=tk.BOTH, expand=True)
        # Start the clock update loop
        self.update_clock()
    def update_clock(self):
        now = datetime.now()
        current_time = time.strftime("%H:%M:%S") + f".{int(now.microsecond / 10000):02d}"
        self.time_label.config(text=current_time)
        # Schedule this method to be called again after 1 second
        self.root.after(1, self.update_clock)#it was like that: after(1000, self.update_clock) and microseconds was broken and not updated in right time, too slow
if __name__ == "__main__":
    root = tk.Tk() # <-- this is the "root" window - here we create main window related to OS
    clock = DigitalClock(root) # clock is the 'self' - instance of a blueprint class DigitalClock
    root.mainloop()
