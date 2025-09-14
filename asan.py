import tkinter as tk
import random
import time

class ReactionGame:
    def __init__(self,root):
        self.root = root
        self.root.title("Reaction test")
        self.root.geometry("400x300")
        self.root.resizable(False,False)

        self.label = tk.Label(root, text="Press start",font=("Arial",24), bg="white")
        self.label.pack(expand=True, fill="both")


        self.button = tk.Button(root , text="Start", font=("Arial", 20),command=self.start_game)
        self.button.pack(pady=20)

        self.start_time = None

    def start_game(self):
        self.label.config(text="Wait green...", bg="red", fg="white")
        self.button.config(text="Stop", state="disabled")
        delay = random.randint(2000 , 5000)
        self.root.after(delay,self.show_green)

    def show_green(self):
        self.label.config(text ="Click", bg="green", fg="white")
        self.start_time = time.time()
        self.button.config(state="normal", command=self.stop_game)

    def stop_game(self):
        if self.start_time is None:
            self.label.config(text="Early!", bg="orange", fg="Black")
        else:
            reaction_time = (time.time() - self.start_time) * 1000
        
        self.label.config(text=f"Reaction time is{int(reaction_time)}ms",bg="blue", fg ="white")
        
        self.button.config(text="Start", command=self.start_game)

        self.start_time = None

root = tk.Tk()
game = ReactionGame(root)
root.mainloop()