import tkinter as tk
import customtkinter as ctk # Import the library
from pathlib import Path
from datetime import datetime
from day_split_widget import DaySplitWidget
from workout_table_widget import WorkoutTableWidget
from exercise_lib_widget import ExerciseLibWidget

class MainWindow(ctk.CTkFrame): # Use CTkFrame
    def __init__(self, parent):
        super().__init__(parent)

        # -- Load custom font --
        parent_path = Path(__file__).parent
        fonts_path = parent_path / "fonts"
        ctk.FontManager.load_font(str(fonts_path / "iannnnn-DOG-Regular.ttf"))
        ctk.FontManager.load_font(str(fonts_path / "iannnnn-DOG-Bold.ttf"))
        ctk.FontManager.load_font(str(fonts_path / "iannnnn-DOG-Light.ttf"))
        
        self.parent = parent
        self.parent.title("Workout Tracker")
        self.parent.geometry("1300x600")


        # --- Create the frames ---
        # No need to set bg color here, it's handled by the theme
        self.header_frame = ctk.CTkFrame(self, fg_color="white") 
        self.content_frame = ctk.CTkFrame(self, fg_color="white")
        self.buttom_frame = ctk.CTkFrame(self, fg_color="white")

        # --- Configure the place and relative coordinates of the frames ---
        self.header_frame.place(relx=0, rely=0, relwidth=1, relheight=0.2)
        self.content_frame.place(relx=0, rely=0.2, relwidth=1, relheight=0.75)
        self.buttom_frame.place(relx=0, rely=0.95, relwidth=1, relheight=0.05)

        # --- Add widgets to the header frame ---
        self.title_frame = ctk.CTkFrame(self.header_frame,
                                        fg_color="transparent",
                                        border_color="black",
                                        border_width=2,  
                                        corner_radius=15)
        self.title_frame.place(relx=0.01, rely=0.1, relwidth=0.45, relheight=0.8)
        
        today_str = datetime.now().strftime("%A, %B %d %Y")

        self.title_label = ctk.CTkLabel(self.title_frame, 
                                        text=today_str, 
                                        fg_color="transparent",
                                        text_color="black",
                                        font=('iannnnn-DOG', 30))
        
        self.title_label.pack(fill="both", expand=True, padx=10, pady=10)

        # TODO Working related to database
        self.working_label = ctk.CTkLabel(self.header_frame, 
                                         text="Today is Upperbody", 
                                         fg_color="transparent",
                                         text_color="black",
                                         font=('iannnnn-DOG', 40),
                                         )
        self.working_label.place(relx=0.5, rely=0.1, relwidth=0.45, relheight=0.8)

        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=5)
        self.content_frame.grid_columnconfigure(1, weight=100)
        self.content_frame.grid_columnconfigure(2, weight=30)

        # -- Add widgets to the content frame ---
        self.day_split_frame = ctk.CTkFrame(self.content_frame,
                                            fg_color="white",
                                            border_color="black",
                                            border_width=2,  
                                            )
        self.day_split_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        self.workout_table_frame = ctk.CTkFrame(self.content_frame,
                                           fg_color="white",
                                           border_color="black",
                                           border_width=2,  
                                           )
        self.workout_table_frame.grid(row=0, column=1, sticky="nsew", padx=5, pady=5,)

        self.exercise_lib_frame = ctk.CTkFrame(self.content_frame,
                                        fg_color="white",
                                        border_color="black",
                                        border_width=2,  
                                       )
        self.exercise_lib_frame.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)

        # -- Add content to day_split_frame --
        self.day_split_widget = DaySplitWidget(self.day_split_frame)
        self.day_split_widget.pack(fill="both", expand=True, padx=10, pady=10)

        # * -- Add content to workout_table_frame -- 
        self.workout_table = WorkoutTableWidget(self.workout_table_frame)
        self.workout_table.pack(fill="both", expand=True, padx=5, pady=5)

        # * -- Add content to exercise_lib_frame --
        self.exercise_lib = ExerciseLibWidget(self.exercise_lib_frame)
        self.exercise_lib.pack(fill="both", expand=True, padx=5, pady=5)

        # --- Add widgets to the bottom frame ---
        self.credit_label = ctk.CTkLabel(self.buttom_frame, 
                                         text="This application is my side project for practicing Python programming.", 
                                         fg_color="transparent",
                                         text_color="#9f9f9f",
                                         font=('iannnnn-DOG', 20),
                                         anchor=ctk.W
                                         )
        self.credit_label.pack(fill="both", expand=True, padx=10)

if __name__ == "__main__":
    # Use CTk instead of Tk
    root = ctk.CTk() 
    app = MainWindow(root)
    app.pack(fill="both", expand=True)
    root.mainloop()