import tkinter as tk

from Functions import check_bounds, check_tkinter_bounds, Is_Game_Over
from StartMenu import StartMenu


class Tkinter_Logic():
    def __init__(self, tab):
        self.saved=False
        self.timer_seconds = 0
        self.timer_minutes = 0
        self.tab = tab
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

        self.btn = [[None for _ in range(self.tab.size)] for _ in range(self.tab.size)]
        for i in range(self.tab.size):
            for j in range(self.tab.size):
                btn = tk.Button(frame, text="", width=3, height=2, command=lambda x=i, y=j: self.klik(x, y))
                btn.grid(row=i, column=j)
                btn.bind("<Button-3>", lambda e, x=i, y=j: self.RightClick(x, y))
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




    @Is_Game_Over
    def RightClick(self, i, j):
        if(not self.tab.Showed_tab[i][j] and not self.tab.TaggedArray[i][j]):
            self.btn[i][j].config(text="🚩", bg="#add8e6")
            self.tab.TaggedArray[i][j] = True
        else:
            if(not self.tab.Showed_tab[i][j] and self.tab.TaggedArray[i][j]):
                self.btn[i][j].config(text=" ", bg="SystemButtonFace")
                self.tab.TaggedArray[i][j] = False
    @Is_Game_Over
    def klik(self, i, j):
        if(not self.tab.Showed_tab[i][j]):
            print(f"klik {i}, {j}")
            if(self.tab.BombsArray[i][j]):
                self.ShowAllBombs()
            else:
                self.ShowNearNumbers(i, j)
    def on_resize(self, event):
        if event.widget == self.root:
            self.overlay_label.place(relx=0.5, rely=0.5, anchor="center")
    @check_tkinter_bounds
    def ShowNearNumbers(self, x, y):
        if self.tab.NearArray[x][y] == 0:
            self.tab.Showed_tab[x][y] = True
            self.tab.Revealed_Cells += 1
            value = self.tab.NearArray[x][y]
            self.btn[x][y].config(text=str(value) if value != 0 else "", bg="#a9c7ee")
            self.ShowNearNumbers(x-1, y-1)
            self.ShowNearNumbers(x-1, y)
            self.ShowNearNumbers(x-1, y+1)
            self.ShowNearNumbers(x, y-1)
            self.ShowNearNumbers(x, y+1)
            self.ShowNearNumbers(x+1, y-1)
            self.ShowNearNumbers(x+1, y)
            self.ShowNearNumbers(x+1, y+1)
        else:
            self.tab.Showed_tab[x][y] = True
            value = self.tab.NearArray[x][y]
            self.tab.Revealed_Cells += 1
            self.btn[x][y].config(text=str(value) if value != 0 else "", bg="#7AA2C4")
        if(self.tab.Revealed_Cells >= self.tab.size*self.tab.size - self.tab.BombsAmount):
            self.Win()


    def ShowAllBombs(self):
        for i in range(self.tab.size):
            for j in range(self.tab.size):
                if(self.tab.BombsArray[i][j]):
                    self.btn[i][j].config(text="💣", bg="red")
        self.Lose()

    def Win(self):
        if not self.saved:
            self.tab.Win(self.timer_minutes, self.timer_seconds)
            label=tk.Label(self.root, text="Win", font=("Arial", 80, "bold"), fg="green")
            label.place(relx=0.5, rely=0.5, anchor="center")
            self.saved = True

    def Lose(self):
        if not self.saved:
            self.tab.Lose(self.timer_minutes, self.timer_seconds)
            label = tk.Label(self.root, text="Lose", font=("Arial", 80, "bold"), fg="red")
            label.place(relx=0.5, rely=0.5, anchor="center")
            self.saved = True
            self.root.after(3000, self.BackToMenu)
    def BackToMenu(self):
        self.root.destroy()
        StartMenu()
    def update_timer(self):
        self.timer_seconds += 1
        if(self.timer_seconds >= 60):
            self.timer_seconds = 0
            self.timer_minutes+=1
        if(not self.tab.end):
            self.timer.config(text=f"{self.timer_minutes:02d}:{self.timer_seconds:02d}")
            if not self.tab.end:
                self.root.after(1000, self.update_timer)






