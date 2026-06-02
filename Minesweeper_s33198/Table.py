import random
from Hardness_Levels import Hardness_Levels
from Save import Save
from Functions import check_bounds


class Table:
    def __init__(self, Hardness):
        self.Hardness = Hardness
        self.end=False
        self.size = Hardness_Levels[Hardness][0]
        self.Showed_tab = [[False for _ in range(self.size)] for _ in range(self.size)]
        self.Revealed_Cells=0
        self.BombsAmount = int(Hardness_Levels[Hardness][1])
        self.BombsArray = [[False for _ in range(self.size)] for _ in range(self.size)]
        self.TaggedArray = [[False for _ in range(self.size)] for _ in range(self.size)]

        #Przypisuje bomby do pol
        for i in range(self.BombsAmount):
            x = random.randint(0, self.size-1)
            y = random.randint(0, self.size-1)
            while(self.BombsArray[x][y]):
                x = random.randint(0, self.size - 1)
                y = random.randint(0, self.size - 1)
            self.BombsArray[x][y] = True

        #Wypisuje pomocniczą tabele z bombami w terminalu
        for k in range (self.size):
            for j in range (self.size):
                if(self.BombsArray[k][j]):
                    print(1, end="")
                else:
                    print(0, end="")
            print()

        #Tworzy tablice pobliskich bomb
        self.NearArray = [[0 for _ in range(self.size)] for _ in range(self.size)]

        #Wywoluje funkcje rekurencyjna opisana ponizej
        for i in range(self.size):
            for j in range(self.size):
                if(self.BombsArray[i][j]):
                    self.Nearest(i, j)
        for k in range(self.size):
            for j in range(self.size):
                print(self.NearArray[k][j], end="".ljust(4))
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
        self.NearArray[x][y] = -10

    #Tworzy tablice cyfr oznaczajacych odleglosci do bomb
    @check_bounds
    def Bomb_Nearby(self, x, y):
        self.NearArray[x][y]+=1

    #Wypisuje wynik i przekazuje dane dalej do funkcji zapisujacej
    def End(self, minutes, seconds, Result):
        self.end = True
        print(Result)
        Save.Save(minutes, seconds, self.Hardness, Result, self.Revealed_Cells)

    #Generator - podaje pozycje wszystkich bomb
    def All_Bombs_Position(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.BombsArray[i][j]:
                    yield i, j


















