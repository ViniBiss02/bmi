import tkinter as tk
from tkinter import ttk

def convert():
    mile_input = entryVar.get()
    km_output = mile_input * 1.6
    output_string.set(km_output)

#window
window = tk.Tk()
window.title("My first GUI")
window.geometry("500x500")

#title
title_label = ttk.Label(master = window, text = "My first GUI", font=("JetBrains Mono", 24, "bold"))
title_label.pack()

#input
input_frame = ttk.Frame(master = window)

entryVar = tk.IntVar()
entry = ttk.Entry(master = input_frame, textvariable = entryVar)

button = ttk.Button(master = input_frame, text = "Converter", command= convert)

#pack_input
entry.pack(side = 'left', padx = 10)
button.pack(side = 'left')
input_frame.pack()

# output
output_string = tk.StringVar()
output_label = ttk.Label(master = window,
                         text = "Output",
                         font=("JetBrains Mono", 24, "bold"),
                         textvariable = output_string)
output_label.pack(side = 'top', pady = 30)

#run
window.mainloop()