import json
from datetime import datetime
from unittest import result


class Load:
    @staticmethod
    def Load():
        with open("wynik.txt", "r", encoding="utf-8") as plik:
            result=[json.loads(line) for line in plik]
        return result

