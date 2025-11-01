import tkinter as tk
from tkinter import ttk
import customtkinter as ctk # Import the library

class ExerciseListItem(ctk.CTkFrame):
    def __init__(self, parent, exercise_name):
        super().__init__(parent, fg_color="#f0f0f0", corner_radius=8)
        self.exercise_name = exercise_name

        ctk.CTkLabel(self,
                    text=exercise_name,
                    font=('iannnnn-DOG', 20),
                    fg_color="pink",
                    text_color="black").pack(side="left", padx=5)
        
        ctk.CTkButton(self, text="Delete", width=50,
                                         command=self.delete_exercise).pack(side="right", padx=5, pady=5)
        ctk.CTkButton(self, text="Edit", width=50,
                                         command=self.edit_exercise).pack(side="right", padx=5, pady=5)
    
    def edit_exercise(self):
        print("edit exercise")

    def delete_exercise(self):
        print("delete exercise")

class ExerciseLibWidget(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="blue")

        ctk.CTkLabel(self, 
                    text="ตั้งค่าการพัฒนา",
                    font=('iannnnn-DOG', 25),
                    fg_color="red",
                    text_color="black").pack()
        
        self.scrollable_frame = ctk.CTkScrollableFrame(self, fg_color="green")
        self.scrollable_frame.pack(expand=True, fill='both', pady=5)

        self.add_button = ctk.CTkButton(self, text="+", 
                                      font=('iannnnn-DOG', 25),
                                      fg_color="orange",
                                      corner_radius=10,
                                      command=self.add_new_exercise)
        self.add_button.pack()
    
    def add_exercise_item(self, name):
        """สร้างและเพิ่ม ExerciseListItem ใหม่ลงใน scrollable_frame"""
        item = ExerciseListItem(self.scrollable_frame, name)
        item.pack(fill="x", pady=4, padx=5)

    def add_new_exercise(self):
        dialog = ctk.CTkInputDialog(text="ชื่อท่าออกกำลังกาย: ", title="เพิ่มท่าออกกำลังกาย")
        exercise_name = dialog.get_input()

        self.add_exercise_item( exercise_name )
