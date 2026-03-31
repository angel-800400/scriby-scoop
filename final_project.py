from tkinter import *
import tkinter as tk
import os
import random
from colorama import Fore
from tkinter import messagebox, simpledialog, scrolledtext,StringVar,PhotoImage,colorchooser,scrolledtext
import time
import threading
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import numpy as np
import pyfiglet
from PIL import Image, ImageTk
import mysql.connector as my

text=pyfiglet.figlet_format('Welcome  to  Scriby  Scoop',font='isometric2',width=100)
print(Fore.RED+text)

name=input(('Enter your name:'))
age=int(input('Age:'))
mobile_no=int(input('Mobile number:'))
conn=my.connect(host='localhost',User='root',passwd='Tvmd@123',database='yalini_anand')
cur=conn.cursor()
cur.execute('Insert into register (name,age,mobile_no) values({},{},{})'.format(name,age,mobile_no))
conn.commit()
print('/n/n/n')

def to_do_list():
  class TodoApp:
    def __init__(self, master):
        self.master = master
        master.title("To Do List App")

        
        self.bg_image = Image.open(r"c:\Users\MY-PC\Downloads\Yalini anand\yalini project\to do try.jpg")  
        self.bg_image = self.bg_image.resize((400, 400))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        
        self.canvas = tk.Canvas(master, width=800, height=800)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.tasks = self.load_tasks()

        self.task_input = StringVar()
        
        
        self.task_entry = tk.Entry(master, textvariable=self.task_input)
        self.task_entry.place(x=20, y=20, width=280)

        
        self.add_task_button = tk.Button(master, text="Add Task", command=self.add_task)
        self.add_task_button.place(x=310, y=20)

        
        self.task_listbox = Listbox(master, selectmode=tk.SINGLE)
        self.task_listbox.place(x=20, y=60, width=300, height=300)

        
        self.scrollbar = Scrollbar(master, orient="vertical", command=self.task_listbox.yview)
        self.scrollbar.place(x=320, y=60, height=300)
        self.task_listbox.config(yscrollcommand=self.scrollbar.set)

        
        self.delete_task_button = tk.Button(master, text="Delete Task", command=self.delete_task)
        self.delete_task_button.place(x=310, y=365)

        
        self.update_task_listbox()

    def add_task(self):
        task = self.task_input.get()
        if task:
            self.tasks.append(task)
            self.update_tasks_file()
            self.update_task_listbox()
            self.task_input.set('')  
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task(self):
        try:
            selected_task_index = self.task_listbox.curselection()[0]
            deleted_task = self.tasks.pop(selected_task_index)
            self.update_tasks_file()
            self.update_task_listbox()
        except IndexError:
            messagebox.showwarning("Warning", "You must select a task to delete.")

    def update_task_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                tasks = file.read().splitlines()
                return tasks
        except FileNotFoundError:
            return [] 

    def update_tasks_file(self):
        with open("tasks.txt", "w") as file:
            file.write("\n".join(self.tasks))


  if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.geometry("400x400")
    root.mainloop()
  main_menu()




def note_taking():
   class NoteTakingApp:
      def __init__(self, master):
          self.master = master
          self.master.title("Note Taking App")

          self.text_area = scrolledtext.ScrolledText(self.master, wrap=tk.WORD, width=100, height=20)
          self.text_area.pack(pady=50)

          self.menu_bar = tk.Menu(self.master)
          self.master.config(menu=self.menu_bar)

          self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
          self.menu_bar.add_cascade(label="File", menu=self.file_menu)
          self.file_menu.add_command(label="New Note", command=self.new_note)
          self.file_menu.add_command(label="Save Note", command=self.save_note)
          self.file_menu.add_command(label="Load Note", command=self.load_note)
          self.file_menu.add_separator()
          self.file_menu.add_command(label="Exit", command=self.master.quit)

          self.edit_menu = tk.Menu(self.menu_bar, tearoff=0)
          self.menu_bar.add_cascade(label="Edit", menu=self.edit_menu)
          self.edit_menu.add_command(label="Clear", command=self.clear_text)

      def new_note(self):
          self.text_area.delete(1.0, tk.END)

      def save_note(self):
        note_content = self.text_area.get(1.0, tk.END)
        if note_content.strip():
            file_name = simpledialog.askstring("Save Note", "Enter file name:")
            if file_name:
                with open(file_name + ".txt", 'w') as f:
                    f.write(note_content)
                messagebox.showinfo("Success", "Note saved successfully!")
        else:
            messagebox.showerror("Error", "Cannot save an empty note!")

      def load_note(self):
        file_name = simpledialog.askstring("Load Note", "Enter file name to load:")
        if file_name:
            try:
                with open(file_name + ".txt", 'r') as f:
                    note_content = f.read()
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.INSERT, note_content)
            except FileNotFoundError:
                messagebox.showerror("Error", "File not found!")

      def clear_text(self):
        self.text_area.delete(1.0, tk.END)

   if __name__ == "__main__":
    root = tk.Tk()
    app = NoteTakingApp(root)
    root.mainloop()
    main_menu()



def vocabulary_practice():
  

  class LanguageLearningApp:

    def __init__(self):

        self.vocabulary = {}
        self.progress = {}

    def add_word(self, word, translation):

        self.vocabulary[word] = translation
        self.progress[word] = 0
        print(f"Added word: {word} - {translation}")

    def practice(self):

        if not self.vocabulary:

            print("No words to practice. Add some words first!")
            print('\n\n')
            return

        word = random.choice(list(self.vocabulary.keys()))
        translation = self.vocabulary[word]

        print(f"Translate the word: {word}")
        user_translation = input("Your translation: ")
        print('\n\n')

        if user_translation.lower() == translation.lower():

            print("Correct!")
            print('\n\n')
            self.progress[word] += 1

        else:

            print(f"Incorrect! The correct translation is: {translation}")
            print('\n\n')

    def show_progress(self):

        if not self.progress:

            print("No progress to show. Add and practice words first!")

            print('\n\n')
            return

        print("Progress:")
        print('\n\n')

        for word, score in self.progress.items():

            print(f"{word}: {score} correct answers")
            print('\n\n')


  def main():

    app = LanguageLearningApp()

    while True:
        print("\n\nLanguage Learning App\n\n")
        print("1. Add a new word\n")
        print("2. Practice vocabulary\n")
        print("3. Show progress\n")
        print("4. Exit\n\n")

        choice = input("Choose an option: ")
        print('\n\n')

        if choice == '1':
            word = input("Enter the word: ")
            print('\n\n')

            translation = input("Enter the translation: ")
            print('\n\n')

            app.add_word(word, translation)
        elif choice == '2':
            app.practice()
        elif choice == '3':
            app.show_progress()
        elif choice == '4':
            print("Exiting the app. Goodbye!")

            print('\n\n')
            main_menu()
        else:
            print("Invalid choice. Please try again.")
            print('\n\n')

  if __name__ == "__main__":
    main()





def focus_timer():
  class FocusEnhancerApp:
    def __init__(self, master):
        self.master = master
        master.title("Focus Enhancer")

        self.timer_label = tk.Label(master, text="Time Remaining:", font=("Helvetica", 14))
        self.timer_label.pack()

        self.time_var = tk.StringVar()
        self.time_var.set("00:00")
        self.remaining_time_label = tk.Label(master, textvariable=self.time_var, font=("Helvetica", 48))
        self.remaining_time_label.pack()

        self.start_button = tk.Button(master, text="Start Focus Timer", command=self.start_timer)
        self.start_button.pack()

        self.reset_button = tk.Button(master, text="Reset Timer", command=self.reset_timer)
        self.reset_button.pack()

        self.focus_duration = 25 
        self.timer_running = False

    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.end_time = datetime.now() + timedelta(minutes=self.focus_duration)
            threading.Thread(target=self.run_timer).start()

    def run_timer(self):
        while self.timer_running and datetime.now() < self.end_time:
            remaining_time = self.end_time - datetime.now()
            minutes, seconds = divmod(int(remaining_time.total_seconds()), 60)
            self.time_var.set(f"{minutes:02}:{seconds:02}")
            time.sleep(1)
        self.timer_running = False
        self.time_var.set("00:00")
        self.show_alert()

    def reset_timer(self):
        self.timer_running = False
        self.time_var.set("00:00")

    def show_alert(self):
        alert_window = tk.Toplevel(self.master)
        alert_window.title("Time's Up!")
        alert_message = tk.Label(alert_window, text="Focus time is over! Time to take a break!", font=("Helvetica", 12))
        alert_message.pack()
        ok_button = tk.Button(alert_window, text="OK", command=alert_window.destroy)
        ok_button.pack()

  if __name__ == "__main__":
    root = tk.Tk()
    app = FocusEnhancerApp(root)
    root.mainloop()
    main_menu()





def time_table():
  class TimeTableApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Time Table Maker")
        self.root.geometry("700x1000")
        
        
        self.bg_image = PhotoImage(file=r"c:\Users\MY-PC\Downloads\Yalini anand\yalini project\cat-8762411_1280.png")
        self.bg_label = tk.Label(root, image=self.bg_image)
        self.bg_label.place(relwidth=1, relheight=1)

        self.days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        self.subjects = {day: StringVar() for day in self.days}

        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(self.root, text="Time Table Maker", font=("Helvetica", 24), bg="lightblue")
        title_label.pack(pady=20)

        for day in self.days:
            frame = tk.Frame(self.root, bg="lightyellow")
            frame.pack(pady=5)

            day_label = tk.Label(frame, text=day, font=("Helvetica", 18), bg="lightyellow")
            day_label.pack(side=tk.LEFT, padx=10)

            subject_entry = tk.Entry(frame, textvariable=self.subjects[day], font=("Helvetica", 14))
            subject_entry.pack(side=tk.LEFT, padx=10)

        save_button = tk.Button(self.root, text="Save Time Table", command=self.save_timetable, font=("Helvetica", 16), bg="lightgreen")
        save_button.pack(pady=20)

    def save_timetable(self):
        timetable = {day: self.subjects[day].get() for day in self.days}
        with open("timetable.txt", "w") as file:
            for day, subject in timetable.items():
                file.write(f"{day}: {subject}\n")
        messagebox.showinfo("Success", "Time Table saved successfully!")

  if __name__ == "__main__":
    root = tk.Tk()
    app = TimeTableApp(root)
    root.mainloop()
    main_menu()





def journal():

   class JournalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Journal App")
        
        
        self.bg_image = Image.open(r"c:\Users\MY-PC\Downloads\Yalini anand\yalini project\journal background.jpg")
        self.bg_image = self.bg_image.resize((800, 600))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        
        self.background_label = tk.Label(root, image=self.bg_photo)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
        
        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 16),bg="#f7f5d2")
        self.text_area.place(relwidth=0.9, relheight=0.8, relx=0.05, rely=0.1)
        
        self.save_button = tk.Button(root, text="Save Entry", command=self.save_entry, font=("Arial", 14))
        self.save_button.place(relx=0.4, rely=0.9, anchor='center')

    def save_entry(self):
        with open("journal_entries.txt", "a") as file:
            file.write(self.text_area.get("1.0", tk.END) + "\n\n")
            self.text_area.delete("1.0", tk.END)

   if __name__ == "__main__":
    root = tk.Tk()
    app = JournalApp(root)
    root.geometry("800x600")
    root.mainloop()
    main_menu()




def mind_map_generator():
   


  class MindMapApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Mind Map Generator")
        
        self.central_idea = ""
        self.branches = []
        self.colors = []

        self.setup_ui()

    def setup_ui(self):
        
        tk.Label(self.master, text="Enter Central Idea:").pack()
        self.central_entry = tk.Entry(self.master)
        self.central_entry.pack()

        
        self.add_branch_button = tk.Button(self.master, text="Add Branch", command=self.add_branch)
        self.add_branch_button.pack()

        
        self.generate_button = tk.Button(self.master, text="Generate Mind Map", command=self.generate_mind_map)
        self.generate_button.pack()

        
        self.save_button = tk.Button(self.master, text="Save Mind Map", command=self.save_mind_map)
        self.save_button.pack()

    def add_branch(self):
        branch = simpledialog.askstring("Input", "Enter Branch Idea:")
        if branch:
            color = colorchooser.askcolor()[1]  
            if color:
                self.branches.append(branch)
                self.colors.append(color)

    def generate_mind_map(self):
        self.central_idea = self.central_entry.get()
        if not self.central_idea:
            messagebox.showwarning("Input Error", "Please enter a central idea.")
            return

        self.plot_mind_map()

    def plot_mind_map(self):
        plt.figure(figsize=(10, 8))
        plt.title("Mind Map", fontsize=20)

        
        plt.text(0.5, 0.9, self.central_idea, ha='center', fontsize=16, bbox=dict(facecolor='lightblue', alpha=0.5))

        
        num_branches = len(self.branches)
        for i, (branch, color) in enumerate(zip(self.branches, self.colors)):
            angle = (i / num_branches) * 2 * np.pi  
            x = 0.5 + 0.3 * np.cos(angle)
            y = 0.9 - 0.3 * np.sin(angle)
            plt.text(x, y, branch, ha='center', fontsize=12, color=color,
                     bbox=dict(facecolor=color, alpha=0.5, edgecolor='black'))

        plt.axis('off')
        plt.show()

    def save_mind_map(self):
        if not self.central_idea:
            messagebox.showwarning("Input Error", "Please generate a mind map first.")
            return
        
        plt.figure(figsize=(10, 8))
        plt.title("Mind Map", fontsize=20)

        
        plt.text(0.5, 0.9, self.central_idea, ha='center', fontsize=16, bbox=dict(facecolor='lightblue', alpha=0.5))

        
        num_branches = len(self.branches)
        for i, (branch, color) in enumerate(zip(self.branches, self.colors)):
            angle = (i / num_branches) * 2 * np.pi
            x = 0.5 + 0.3 * np.cos(angle)
            y = 0.9 - 0.3 * np.sin(angle)
            plt.text(x, y, branch, ha='center', fontsize=12, color=color,
                     bbox=dict(facecolor=color, alpha=0.5, edgecolor='black'))

        plt.axis('off')
        plt.savefig('mind_map.png')  
        plt.close()
        messagebox.showinfo("Saved", "Mind map saved as 'mind_map.png'.")

  if __name__ == "__main__":
    root = tk.Tk()
    app = MindMapApp(root)
    root.mainloop()
    main_menu()





def main_menu():
   print('Hi ',name)
   print('*****************************************************************')
   print('\n\n1. Make a To do list \U0001F5D2\n\n2. Take a note \U0001F4D2\n\n3. Vocabulary Practice \U0001FA90\n\n4. Make a Journal \U0001F4D2\n\n5. Mind map Generator \U0001F9E0\n\n6. Focus Enhancer\U0001F551\n\n7. Create a Time Table\U0001F4C6\n\n8. Exit\n\n')
   print('*****************************************************************')

   ch=int(input('Enter Your choice\U0001F446:'))

   if ch==1:
     to_do_list()

   elif ch==2:
     note_taking()

   elif ch==3:
     vocabulary_practice()

   elif ch==6:
     focus_timer()

   elif ch==5:
     mind_map_generator()

   elif ch==4:
     journal()

   elif ch==7:
     time_table()

   elif ch>8:
      print('The given input is  not valid . Try again')

   else:
      pass
      




main_menu()


   
