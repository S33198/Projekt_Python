import random
from hardness_levels import hardness_levels
from file_functions import Save
from functions import check_bounds, check_tkinter_bounds



class Table:
    def __init__(self, hardness, gui = None):
        self.gui = gui
        self.hardness = hardness
        self.end=False
        self.size = hardness_levels[hardness][0]
        self.showed_tab = [[False for _ in range(self.size)] for _ in range(self.size)]
        self.revealed_cells=0
        self.bombs_amount = int(hardness_levels[hardness][1])
        self.bombs_array = [[False for _ in range(self.size)] for _ in range(self.size)]
        self.tagged_array = [[False for _ in range(self.size)] for _ in range(self.size)]

        #Przypisuje bomby do pol
        for i in range(self.bombs_amount):
            x = random.randint(0, self.size-1)
            y = random.randint(0, self.size-1)
            while(self.bombs_array[x][y]):
                x = random.randint(0, self.size - 1)
                y = random.randint(0, self.size - 1)
            self.bombs_array[x][y] = True

        #Wypisuje pomocniczą tabele z bombami w terminalu
        for k in range (self.size):
            for j in range (self.size):
                if(self.bombs_array[k][j]):
                    print(1, end="")
                else:
                    print(0, end="")
            print()

        #Tworzy tablice pobliskich bomb
        self.near_array = [[0 for _ in range(self.size)] for _ in range(self.size)]

        #Wywoluje funkcje rekurencyjna opisana ponizej
        for i in range(self.size):
            for j in range(self.size):
                if(self.bombs_array[i][j]):
                    self.Nearest(i, j)
        for k in range(self.size):
            for j in range(self.size):
                print(self.near_array[k][j], end="".ljust(4))
            print()

    #Rekurencyjna funkcja ustalajaca ile bomb dookola ma ktore pole
    def Nearest(self, x, y):
        self.Bomb_Nearby(x-1, y-1)
        self.Bomb_Nearby(x-1, y)
        self.Bomb_Nearby(x-1, y+1)
        self.Bomb_Nearby(x, y-1)
        self.Bomb_Nearby(x, y+1)
        self.Bomb_Nearby(x+1, y-1)
        self.Bomb_Nearby(x+1, y)
        self.Bomb_Nearby(x+1, y+1)
        self.near_array[x][y] = -10

    #Tworzy tablice cyfr oznaczajacych odleglosci do bomb
    @check_bounds
    def Bomb_Nearby(self, x, y):
        self.near_array[x][y]+=1

    #Wypisuje wynik i przekazuje dane dalej do funkcji zapisujacej
    def End(self, minutes, seconds, Result):
        self.end = True
        print(Result)
        Save(minutes, seconds, self.hardness, Result, self.revealed_cells)

    #Generator - podaje pozycje wszystkich bomb
    def All_Bombs_Position(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.bombs_array[i][j]:
                    yield i, j

    #Mechanika odslaniania pol po kliknieciu
    @check_tkinter_bounds
    def ShowNearNumbers(self, x, y):
        if self.near_array[x][y] == 0:
            self.showed_tab[x][y] = True
            self.revealed_cells += 1
            #self.gui.ShowButton(x, y)
            self.ShowNearNumbers(x - 1, y - 1)
            self.ShowNearNumbers(x - 1, y)
            self.ShowNearNumbers(x - 1, y + 1)
            self.ShowNearNumbers(x, y - 1)
            self.ShowNearNumbers(x, y + 1)
            self.ShowNearNumbers(x + 1, y - 1)
            self.ShowNearNumbers(x + 1, y)
            self.ShowNearNumbers(x + 1, y + 1)
        else:
            self.showed_tab[x][y] = True
            self.revealed_cells += 1


















