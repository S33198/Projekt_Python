import json
from datetime import datetime

def Data_Type():
    return ["Result", "Minutes", "Seconds", "Hardness", "Revealed_Cells"]

class Save:
    @staticmethod
    def Save(minutes, seconds, Hardness, win, Revealed_Cells):
        dt=Data_Type()
        data = {dt[0]: win,dt[1]: minutes, dt[2]: seconds, dt[3]: Hardness, dt[4]: Revealed_Cells}
        with open("wynik.txt", "a", encoding="utf-8") as plik:
            json.dump(data, plik)
            plik.write("\n")

