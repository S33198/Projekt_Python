import tkinter as tk

from stats import Stats
from hardness_levels import hardness_levels
import table
import saper_gui


class StartMenu:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Menu")
        self.root.geometry("600x600")
        self.hardness = hardness_levels
        self.overlay_image = tk.PhotoImage(file="Images/Menu_overlay.png")
        self.overlay_label = tk.Label(self.root, image=self.overlay_image)
        self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
        self.root.bind('<Configure>', self.on_resize)
        #Tworzy menu
        tk.Label(
            self.root,
            text="PLAY SAPER",
            font=("Times New Roman", 20),
        ).pack(pady=10)
        #przyciski z trybami
        Hard_Levels =["💣EASY💣", "💣MEDIUM💣", "💣HARD💣", "💣IMPOSSIBLE💣"]
        for i in range (4):
            tk.Button(
                self.root,
                text=Hard_Levels[i],
                font=("Times New Roman", 20),
                command=lambda x=i+1: self.PlaySaper(x),
                width=20,
            ).pack(pady=15)
        tk.Button(
            self.root,
            text="STATS",
            font=("Times New Roman", 20),
            command=self.OpenStats,
            width=20,
        ).pack(pady=15)
        self.root.mainloop()
    #Zachowanie przy resize
    def on_resize(self, event):
        if event.widget == self.root:
            self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
    #Otwiera statystyki
    def OpenStats(self):
        self.root.withdraw()
        stats = Stats(self.root)
    #Rozpoczyna gre
    def PlaySaper(self, Hardness):
        tab = None
        match Hardness:
            case 1:
                tab=table.Table("EASY")
            case 2:
                tab=table.Table("MEDIUM")
            case 3:
                tab=table.Table("HARD")
            case 4:
                tab=table.Table("IMPOSSIBLE")
        self.root.destroy()
        tk = saper_gui.Saper_GUI(tab)



