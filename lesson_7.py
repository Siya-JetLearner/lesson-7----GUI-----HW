import tkinter as tk
import random

def flip_coin():
    options = ["Heads", "Tails"]
    result = random.choice(options)
    result_label.config(text=f"It's {result}!")

root = tk.Tk()
root.title("Coin Toss")

label = tk.Label(root, text="Heads or Tails?")
label.pack()

flip_button = tk.Button(root, text="Flip Coin", command=flip_coin)
flip_button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
