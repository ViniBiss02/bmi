import tkinter as tk
from tkinter import ttk

def convert():
    print(int(entry.get()) * 0.001)

#window
window = tk.Tk()
window.title("My first GUI")
window.geometry("500x500")

#title
title_label = ttk.Label(master = window, text = "My first GUI", font=("JetBrains Mono", 24, "bold"))
title_label.pack()

#input
input_frame = ttk.Frame(master = window)
entry = ttk.Entry(master = input_frame)
button = ttk.Button(master = input_frame, text = "Converter", command= convert)

#pack_input
entry.pack(side = 'left', padx = 10)
button.pack(side = 'left')
input_frame.pack()

# output
output_label = ttk.Label(master = window, text = "Output", font=("JetBrains Mono", 24, "bold"))
output_label.pack(side = 'top', pady = 30)

#run
window.mainloop()