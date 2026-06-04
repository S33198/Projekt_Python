import tkinter as tk
from exceptions import ResultFileBadFormatException, FileNotFoundException

from hardness_levels import hardness_levels
from file_functions import Load
from file_functions import Data_Type
import re
class Stats:
    def __init__(self, parent):
        self.parent = parent
        self.root = tk.Toplevel(parent)
        self.root.title("Stats")
        self.root.geometry("600x600")
        self.overlay_image = tk.PhotoImage(file="Images/Menu_overlay.png")
        self.overlay_label = tk.Label(self.root, image=self.overlay_image)
        self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
        self.root.bind('<Configure>', self.on_resize)

        self.Favorite_Mode_Tab = {
            "EASY": 0,
            "MEDIUM": 0,
            "HARD": 0,
            "IMPOSSIBLE": 0,
        }

        #Zmienna w ktorej trzymam statystyki
        stats = {
            "Wins": 0,
            "Losses": 0,
            "Best Time": {
            key: (-1,-1) for key in hardness_levels.keys()
        },
            "Favorite Mode": "None",
            "Revealed_Cells": 0,
        }

        #Liczenie statystyk (regex)
        stats_text=""
        try:
            result=Load()
        except (ResultFileBadFormatException, FileNotFoundException) as e:
            print(f"ERROR: Przechwycono blad: {e}")
            result=[]
        dt=Data_Type()
        if result != []:
            for row in result:
                row_tostring = str(row)
                if re.search(r"Lose", row_tostring ):
                    stats["Losses"]+=1
                elif re.search(r"Win", row_tostring ):
                    stats["Wins"]+=1
                best_time_seconds=(stats["Best Time"][row["Hardness"]][0] * 60 + stats["Best Time"][row["Hardness"]][1])
                row_time_seconds=row["Minutes"]*60+row["Seconds"]
                if row["Result"]== "Win" and (best_time_seconds < 0 or best_time_seconds >= row_time_seconds):
                    stats["Best Time"][row["Hardness"]] = (row["Minutes"], row["Seconds"])
                stats["Revealed_Cells"]+=row["Revealed_Cells"]
                self.Favorite_Mode_Tab[row["Hardness"]]+=1
            stats["Favorite Mode"]=max(self.Favorite_Mode_Tab, key=self.Favorite_Mode_Tab.get)
            stats_text = ("Wins: " + str(stats["Wins"]) + "\nLoses: " + str(
                stats["Losses"]) + "\nBest Times:" + "\nEasy: " +
                          str(stats["Best Time"]["EASY"]) + "\n" + "Medium: " +
                          str(stats["Best Time"]["MEDIUM"]) + "\n" + "Hard: " +
                          str(stats["Best Time"]["HARD"]) + "\n" + "Impossible: " +
                          str(stats["Best Time"]["IMPOSSIBLE"]) + "\nFavorite Mode: " + str(stats["Favorite Mode"]) +
                          "\nRevealed Cells: " + str(stats["Revealed_Cells"])
                          )
        else:
            stats_text="Nie znaleziono zadnych statystyk"




        tk.Label(
            self.root,
            text="STATS",
            fg="red",
            font=("Times New Roman", 30),
        ).pack(pady=10)
        self.my_label = tk.Label(
            self.root,
            text=stats_text,
            font=("Times New Roman", 20),
            justify="left",
            bg=self.root["bg"],
            fg="black"
        )
        self.my_label.pack(padx=100, pady=30, fill="both", expand=True)

        #Powrot do menu
        self.return_to_menu_label = tk.Label(
            self.root,
        )
        rtm_button = tk.Button(
            self.root,
            text="Return to Menu",
            command=self.return_to_menu,
            font=("Times New Roman", 12),
            width=30,
        )
        rtm_button.pack(pady=30)

    def return_to_menu(self):
        print("returning to menu")
        self.root.destroy()
        self.parent.deiconify()
    def on_resize(self, event):
        if event.widget == self.root:
            self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")



