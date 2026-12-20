def vvod_chisel():
    stroka = input().split()
    spisok = []
    for element in stroka:
        spisok.append(int(element))
    return spisok
def poisk_chisel(spisok1, spisok2, spisok3):
    otvet = []
    for chislo in spisok1:
        if chislo not in spisok2 and chislo not in spisok3 and chislo not in otvet:
            otvet.append(chislo)
    return otvet
def srednee(otvet):
    return sum(otvet) / len(otvet)
def vyvod(otvet, sr):
    print(*otvet, sep=" - ")
    print(sr)
def main():
    spisok1 = vvod_chisel()
    spisok2 = vvod_chisel()
    spisok3 = vvod_chisel()

    otvet = poisk_chisel(spisok1, spisok2, spisok3)
    sr = srednee(otvet)
    vyvod(otvet, sr)
main()