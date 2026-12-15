import tkinter as tk
from time import strftime
root = tk.Tk()
root.title("Digtal clock")
root.geometry("350x150")
root.configure(bg="black")

clock = tk.Label(
    root,
    font=("Arial",40,"bold"),
    bg="black",
    fg="lime"
)
clock.pack(expand=True)

def time():
    clock.config(text=strftime("%H:%M:%S"))
    clock.after(1000,time)

time()
root.mainloop()
