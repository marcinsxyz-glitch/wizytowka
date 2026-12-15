tekst = input("Podaj liczbę: ")

try:
    liczba = float(tekst)
    if liczba == 1:
        print("Tak, podana liczba to 1.")
    else:
        print("Nie, to nie jest liczba 1.")
except ValueError:
    print("Błąd: To w ogóle nie jest liczba!")
