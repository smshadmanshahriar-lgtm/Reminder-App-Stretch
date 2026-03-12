import tkinter as tk
from tkinter import messagebox
import time
import datetime

def show_reminder():
    # Initialize a hidden root window
    root = tk.Tk()
    root.withdraw()
    # Make the popup appear on top
    root.attributes("-topmost", True)
    messagebox.showinfo("Stretch Reminder", "Time to stand up and stretch! 🚶‍♂️🏃‍♂️")
    root.destroy()

if __name__ == "__main__":
    print("Stretch Reminder is running...")
    print("You will receive a reminder every 30 minutes.")
    
    interval = 30 * 60  # 30 minutes in seconds
    
    try:
        while True:
            time.sleep(interval)
            now = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{now}] Showing reminder...")
            show_reminder()
    except KeyboardInterrupt:
        print("\nReminder app stopped. Stay healthy!")
