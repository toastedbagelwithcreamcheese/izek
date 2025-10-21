adatok = []

# --- 1. fájl beolvasása ---
with open("olimpiai_ermek.txt", "r", encoding="utf-8") as file:
    for sor in file:
        adatok.append(sor.strip().split(","))

adatok.pop(0)  # fejléc eltávolítása

# --- 2. egyedi évek kigyűjtése ---
evek = sorted({int(sor[0]) for sor in adatok})

# --- 3. év bekérése és ellenőrzése ---
while True:
    ev = input("Kérem adjon meg egy évszámot (vagy 'évek' / 'kilép'): ")

    if ev.lower() == "kilép":
        print("Kilépés a programból.")
        break

    if ev.lower() == "évek":
        print("Elérhető évszámok:")
        for e in evek:
            print(e)
        continue

    if not ev.isnumeric():
        print("Hiba: nem számot adott meg!")
        continue

    ev = int(ev)

    if ev not in evek:
        print(f"A megadott év ({ev}) nem szerepel az adatokban.")
        print("Használja az 'évek' parancsot a listához.")
        continue

    # --- 4. országok kigyűjtése az adott évre ---
    orszagok = []
    for sor in adatok:
        if int(sor[0]) == ev:
            orszag = sor[1].strip()
            if orszag not in orszagok:
                orszagok.append(orszag)

    orszagok.sort()

    print(f"\nA {ev}. évi olimpián az alábbi országok szereztek érmet:")
    for o in orszagok:
        print(o)

    # --- 5. ország bekérése és ellenőrzése ---
    while True:
        valasztott = input("\nKérem adja meg egy ország nevét (vagy 'országok' / 'vissza'): ")

        if valasztott.lower() == "vissza":
            break

        if valasztott.lower() == "országok":
            print("Az elérhető országok:")
            for o in orszagok:
                print(o)
            continue

        if valasztott not in orszagok:
            print("Nincs ilyen ország ebben az évben. Próbáld újra vagy írd be: 'országok'")
            continue

        # --- 6. Kiválasztott ország adatai ---
        arany = ezust = bronz = 0
        for sor in adatok:
            if int(sor[0]) == ev and sor[1].strip() == valasztott:
                arany = int(sor[5])
                ezust = int(sor[6])
                bronz = int(sor[7])
                break

        print(f"\n{valasztott} ({ev}) eredményei:")
        print(f"Arany: {arany}, Ezüst: {ezust}, Bronz: {bronz}")

        # --- 7. Jobban teljesítők számolása ---
        jobbak = 0
        for sor in adatok:
            if int(sor[0]) == ev:  # csak az adott évben
                a = int(sor[5])  # arany
                e = int(sor[6])  # ezüst
                b = int(sor[7])  # bronz

                if (a > arany) or \
                   (a == arany and e > ezust) or \
                   (a == arany and e == ezust and b > bronz):
                    jobbak += 1

        print(f"\nA(z) {valasztott} országnál {jobbak} ország teljesített jobban a {ev}. évi olimpián.\n")
        break  # vissza az évválasztáshoz
