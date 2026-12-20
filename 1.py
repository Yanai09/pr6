def vvod():
    stroka = input()
    chislo = int(input())
    return stroka, chislo
def poisk_slov(stroka, chislo):
    slova = stroka.split(" + ")
    otvet = []
    for slovo in slova:
        slovo = slovo.strip()
        if len(slovo) % chislo == 0 and slovo != "":
            otvet.append(slovo.upper())
    return otvet
def vyvod(otvet):
    print(", ".join(otvet))
def main():
    stroka, chislo = vvod()
    otvet = poisk_slov(stroka, chislo)
    vyvod(otvet)
main()