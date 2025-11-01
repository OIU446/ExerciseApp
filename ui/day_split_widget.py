import tkinter as tk
import customtkinter as ctk # Import the library

GRID_PADX = 8
GRID_PADY = 6

class DaySplitWidget(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self._fg_color = "white"
        self.day_split_label = ctk.CTkLabel(self, 
                                            text="แบ่งวันเล่น", 
                                            fg_color="white",
                                            text_color="black",
                                            font=('iannnnn-DOG', 25))
        
        self.grid_rowconfigure(0, weight=10)
        self.grid_rowconfigure(1, weight=100)
        self.grid_columnconfigure(0, weight=1)


        self.day_split_label.grid(row=0, column=0, sticky="nsew")

        self.day_list_frame = ctk.CTkFrame(self, fg_color="white")
        self.day_list_frame.grid(row=1, column=0, sticky="nsew")

        self.day_list_frame.grid_rowconfigure((0,1,2,3,4,5,6), weight=1)
        self.day_list_frame.grid_columnconfigure(0, weight=1)

        self.button = ctk.CTkButton(self.day_list_frame, text="Sunday", fg_color="#FF8888", font=('iannnnn-DOG', 20), text_color="black",border_width=1,border_color="black")
        self.button.grid(row=0, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Monday", fg_color="#FFF79B", font=('iannnnn-DOG', 20), text_color="black",border_width=1,border_color="black")
        self.button.grid(row=1, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Tuesday", fg_color="#FF95E1", font=('iannnnn-DOG', 20), text_color="black", border_width=1,border_color="black")
        self.button.grid(row=2, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Wednesday", fg_color="#9BFFA8", font=('iannnnn-DOG', 20), text_color="black",border_width=1,border_color="black")
        self.button.grid(row=3, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Thursday", fg_color="#FFB482", font=('iannnnn-DOG', 20), text_color="black",border_width=1,border_color="black")
        self.button.grid(row=4, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Friday", fg_color="#8AD0FF", font=('iannnnn-DOG', 20), text_color="black", border_width=1,border_color="black")
        self.button.grid(row=5, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)

        self.button = ctk.CTkButton(self.day_list_frame, text="Saturday", fg_color="#C595FF", font=('iannnnn-DOG', 20), text_color="black",border_width=1,border_color="black")
        self.button.grid(row=6, column=0, sticky="nsew", padx=GRID_PADX, pady=GRID_PADY)
# ...existing code...