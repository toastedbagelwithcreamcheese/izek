adatok = []

def beolvasas(fajlnev):
    with open(fajlnev, "r", encoding="UTF-8") as f:
        return f.readlines()

def alkoholFogyasztas(a, b, c) -> int:
    sör = a * 5
    bor = b * 11
    rövid = c * 40
    teljesFogyasztas = (sör + bor + rövid) / 100
    return teljesFogyasztas

def adatokFeldolgozasa(fajlnev):
    nyersek = beolvasas(fajlnev)
    nyersek.pop(0)
    feldolgozott = []
    for sor in nyersek:
        line = sor.strip().split(",")
        line[3] = float(line[3])
        line[4] = int(line[4])
        line[5] = float(line[5])        
        Beer_PerCapita = int(line[6])
        Spirit_PerCapita = int(line[7])
        Wine_PerCapita = int(line[8])

        teljes_alkohol_fogyasztas = alkoholFogyasztas(Beer_PerCapita, Wine_PerCapita, Spirit_PerCapita)
        line.append(teljes_alkohol_fogyasztas)
        feldolgozott.append(line)
    return feldolgozott

def adott_fogyasztas(lista):
    szam = input("Kérem adjon meg egy alkoholfogyasztási értéket: ")
    if not szam.isnumeric():
        return "Hiba: Nem egész számot adott meg!"
    szam = int(szam)
    szurt_lista = []
    for sor in lista:
        if sor[-1] > szam:
            szurt_lista.append(f"{sor[0]}: {sor[4]}, Alkohol fogyasztás: {sor[-1]:.2f} liter")
    output = "\n".join(szurt_lista)
    with open("eredmenyek.txt", "w", encoding="UTF-8") as f:
        f.write(output)
    print("A fájlba írás befejeződött.")

adatok = adatokFeldolgozasa("HappinessAlcoholConsumption.txt")
while True:
    menu = input("********FŐMENÜ*******************\n(M) Adott fogyasztás feletti értékek fájlba írása\n(Q) Kilépés\n")
    if menu.lower() == "m":
        adott_fogyasztas(adatok)
    elif menu.lower() == "q":
        break