import json
from datetime import datetime
from unittest import result
from Exceptions import ResultFileBadFormatException, FileNotFoundException


class Load:
    @staticmethod
    def Load():
        try:
            try:
                with open("wynik.txt", "r", encoding="utf-8") as plik:
                    result=[json.loads(line) for line in plik]
                return result
            except json.JSONDecodeError as e:
                raise ResultFileBadFormatException("Zly format pliku 'wynik.txt', nie mozna pobrac danych")
            except FileNotFoundError as e:
                raise FileNotFoundException("Nie znaleziono pliku 'wynik.txt', nie mozna podac statystyk")
        except (ResultFileBadFormatException, FileNotFoundException) as e:
            print("Statystyki sie nie wczytaly w wyniku obslugiwanego bledu!")
            return []




