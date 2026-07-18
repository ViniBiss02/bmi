import customtkinter as ctk
from settings import *
import tkinter as tk

class App(ctk.CTk):
    def __init__(self):

        #window setup
        super().__init__(fg_color= GREEN)
        self.title('')
        self.iconbitmap('VSB.ico')
        self.geometry('400x400')

        self.mainloop()

App()