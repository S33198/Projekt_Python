import json
from datetime import datetime


class Save:
    @staticmethod
    def Save(minutes, seconds, Hardness, win, Revealed_Cells):
        data = {"Result": win,"Minutes": minutes, "Seconds": seconds, "Hardness": Hardness, "Revealed_Cells": Revealed_Cells}
        with open("wynik.txt", "a", encoding="utf-8") as plik:
            json.dump(data, plik)

