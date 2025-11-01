import tkinter as tk
import customtkinter as ctk # Import the library
from tkinter import ttk

class WorkoutTableWidget(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, borderwidth=2, relief="groove", bg="white")
        
        ctk.CTkLabel(self,text="ตารางที่ต้องเล่นวันนี้", 
                    fg_color="white",
                    text_color="black",
                    width=200,
                    font=('iannnnn-DOG', 25)).pack(anchor='nw')
        
        ctk.CTkButton(self,text="ส่งออกตาราง", 
                     fg_color="white",
                     text_color="black",
                     width=150,
                     font=('iannnnn-DOG', 20)).place(relx=1.0, rely=0.0, anchor='ne')

        columns = ('ท่าออกกำลังกาย', 'น้ำหนัก', 'จำนวนครั้ง', 'จำนวนเซต', 'Note')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        
        self.tree.heading('ท่าออกกำลังกาย', text='ท่าออกกำลังกาย')
        self.tree.column('ท่าออกกำลังกาย', width=150)
        self.tree.heading('น้ำหนัก', text='น้ำหนัก')
        self.tree.column('น้ำหนัก', width=25)
        self.tree.heading('จำนวนครั้ง', text='จำนวนครั้ง')
        self.tree.column('จำนวนครั้ง', width=25)
        self.tree.heading('จำนวนเซต', text='จำนวนเซต')
        self.tree.column('จำนวนเซต', width=25)
        self.tree.heading('Note', text='Note')
        self.tree.column('Note', width=200)



        self.tree.pack(expand=True, fill='both')