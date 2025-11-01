# file: ui/workout_table_widget.py
import tkinter as tk
from tkinter import ttk

class WorkoutTableWidget(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, borderwidth=2, relief="groove")
        
        tk.Label(self, text="ตารางออกกำลังกายวันนี้", font=("Arial", 14, "bold")).pack(pady=10)
        
        columns = ('ท่าออกกำลังกาย', 'น้ำหนัก', 'จำนวนครั้ง', 'จำนวนเซต', 'Note')
        self.tree = ttk.Treeview(self, columns=columns, show='headings')
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
            
        self.tree.pack(expand=True, fill='both', padx=10, pady=10)
        
    def update_table(self, exercises):
        """ล้างข้อมูลเก่าและเพิ่มข้อมูลใหม่ลงในตาราง"""
        # ลบข้อมูลเก่าทั้งหมด
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # เพิ่มข้อมูลใหม่
        for exercise in exercises:
            self.tree.insert('', tk.END, values=(
                exercise.get('name', 'None'),
                exercise.get('weight', 'None'),
                exercise.get('reps', 'None'),
                exercise.get('sets', 'None'),
                exercise.get('note', 'None')
            ))

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Workout Table Widget Test")
    
    workout_table = WorkoutTableWidget(root)
    workout_table.pack(expand=True, fill='both', padx=20, pady=20)
    
    # ตัวอย่างข้อมูลทดสอบ
    sample_exercises = [
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
        {'name': 'Push Ups', 'weight': 'Bodyweight', 'reps': 15, 'sets': 3, 'note': 'Keep back straight'},
        {'name': 'Squats', 'weight': 'Bodyweight', 'reps': 20, 'sets': 4, 'note': ''},
        {'name': 'Dumbbell Curls', 'weight': '10kg', 'reps': 12, 'sets': 3, 'note': 'Slow and controlled'},
    ]
    
    workout_table.update_table(sample_exercises)
    
    root.mainloop()