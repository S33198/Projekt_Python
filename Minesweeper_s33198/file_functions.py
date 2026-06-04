import json
from exceptions import ResultFileBadFormatException, FileNotFoundException

#Wynik (Win/Lose), minuty (int), sekundy(int), poziom trudnosci, odsloniete komorki
def Data_Type():
    return ["Result", "Minutes", "Seconds", "Hardness", "Revealed_Cells"]


#Zapis statystyk z danej gry
@staticmethod
def Save(minutes, seconds, Hardness, win, Revealed_Cells):
    dt=Data_Type()
    data = {dt[0]: win,dt[1]: minutes, dt[2]: seconds, dt[3]: Hardness, dt[4]: Revealed_Cells}
    with open("wynik.txt", "a", encoding="utf-8") as plik:
        json.dump(data, plik)
        plik.write("\n")

#Wczytywanie poszczegolnych statystyk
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




