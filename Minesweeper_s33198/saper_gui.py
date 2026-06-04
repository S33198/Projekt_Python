import tkinter as tk

from functions import check_bounds, check_tkinter_bounds, Is_Game_Over
from start_menu import StartMenu


class Saper_GUI():
    def __init__(self, tab):
        #ZAPIS
        self.saved=False
        #timer
        self.timer_seconds = 0
        self.timer_minutes = 0
        #tablica z klasy (table.py)
        self.tab = tab
        #okno
        self.root = tk.Tk()
        self.root.title("Saper")
        self.root.geometry("700x700")

        #Grafika z tylu
        self.overlay_image = tk.PhotoImage(file="Images/Menu_overlay.png")
        self.overlay_label = tk.Label(self.root, image=self.overlay_image)
        self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
        self.root.bind("<Configure>", self.on_resize)


        frame = tk.Frame(self.root,
                         bd=5,
                         relief="raised"
                         )
        frame.grid(row=0, column=0, pady=(20, 5))
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        #Rozstawianie przyciskow na planszy
        self.btn = [[None for _ in range(self.tab.size)] for _ in range(self.tab.size)]
        for i in range(self.tab.size):
            for j in range(self.tab.size):
                btn = tk.Button(frame, text="", width=3, height=2, command=lambda x=i, y=j: self.klik(x, y))
                btn.grid(row=i, column=j)
                btn.bind("<Button-3>", lambda e, x=i, y=j: self.toggle_flag(x, y))
                self.btn[i][j] = btn

        # Timer
        self.timer = tk.Label(self.root, text="00:00", font=("Arial", 20))
        self.timer.grid(row=1, column=0, pady=(5, 20))

        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        #Timer
        self.update_timer()
        self.root.mainloop()



    #Dodawanie flag
    @Is_Game_Over
    def toggle_flag(self, x, y):
        if (not self.tab.showed_tab[x][y]) and (not (x, y) in self.tab.tagged):
            self.btn[x][y].config(text="🚩", bg="#add8e6")
            self.tab.tagged.add((x, y))
        else:
            if(not self.tab.showed_tab[x][y]) and ((x, y) in self.tab.tagged):
                self.btn[x][y].config(text="", bg="SystemButtonFace")
                self.tab.tagged.remove((x, y))

    @ Is_Game_Over
    def klik(self, i, j):
        if(not self.tab.showed_tab[i][j]):
            print(f"klik {i}, {j}")
            if(self.tab.bombs_array[i][j]):
                self.ShowAllBombs()
            else:
                self.tab.ShowNearNumbers(i, j)
                self.ShowButtons()
                if self.tab.revealed_cells >= self.tab.size * self.tab.size - self.tab.bombs_amount:
                    self.Win()
    def on_resize(self, event):
        if event.widget == self.root:
            self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")

    #Pokazuje przyciski na podstawie tab.showed_tab
    def ShowButtons(self):
        for x in range(0, self.tab.size):
            for y in range(0, self.tab.size):
                if self.tab.showed_tab[x][y]:
                    self.btn[x][y].config(text=str(self.tab.near_array[x][y]) if self.tab.near_array[x][y] != 0 else "", bg="#a9c7ee")
    #Pokazuje wszystkie bomby i konczy gre (jako przegrana)
    def ShowAllBombs(self):
        for i, j in self.tab.All_Bombs_Position():
                    self.btn[i][j].config(text="💣", bg="red")
        self.Lose()
    #Wygrana
    def Win(self):
        if not self.saved:
            self.tab.End(self.timer_minutes, self.timer_seconds, "Win")
            label=tk.Label(self.root, text="Win", font=("Arial", 80, "bold"), fg="green")
            label.place(relx=0.5, rely=0.5, anchor="center")
            self.saved = True
            self.root.after(3000, self.BackToMenu)
    #Przegrana
    def Lose(self):
        if not self.saved:
            self.tab.End(self.timer_minutes, self.timer_seconds, "Lose")
            label = tk.Label(self.root, text="Lose", font=("Arial", 80, "bold"), fg="red")
            label.place(relx=0.5, rely=0.5, anchor="center")
            self.saved = True
            self.root.after(3000, self.BackToMenu)
    #Powrot do menu po zakonczeniu gry
    def BackToMenu(self):
        self.root.destroy()
        StartMenu()

    #Odmierzanie czasomierza, konwersja sekundy na minuty
    def update_timer(self):
        self.timer_seconds += 1
        if(self.timer_seconds >= 60):
            self.timer_seconds = 0
            self.timer_minutes+=1
        if(not self.tab.end):
            self.timer.config(text=f"{self.timer_minutes:02d}:{self.timer_seconds:02d}")
            if not self.tab.end:
                self.root.after(1000, self.update_timer)






