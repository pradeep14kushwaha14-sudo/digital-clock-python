
import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Premium Digital Clock")
root.geometry("850x450")
root.configure(bg="#080D18")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="DIGITAL CLOCK",
    font=("Arial", 22, "bold"),
    fg="#00E5FF",
    bg="#080D18"
)
heading.pack(pady=(35, 10))

# Clock display
clock = tk.Label(
    root,
    font=("Arial", 75, "bold"),
    fg="#00E5FF",
    bg="#080D18"
)
clock.pack(pady=20)

# Date display
date_label = tk.Label(
    root,
    font=("Arial", 18),
    fg="#FFFFFF",
    bg="#080D18"
)
date_label.pack(pady=5)

# Day display
day_label = tk.Label(
    root,
    font=("Arial", 14),
    fg="#8998B5",
    bg="#080D18"
)
day_label.pack(pady=5)

def update_clock():
    current_time = strftime("%I:%M:%S %p")
    current_date = strftime("%d %B %Y")
    current_day = strftime("%A")

    clock.config(text=current_time)
    date_label.config(text=current_date)
    day_label.config(text=current_day)

    root.after(1000, update_clock)

update_clock()

root.mainloop()
