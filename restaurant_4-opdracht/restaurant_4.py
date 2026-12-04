menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 5)
}

bestellingen = []


def toon_menu():
    print("\n--- Menukaart ---")
    for gerecht, (prijs, tijd) in menu.items():
        print(f"{gerecht}: €{prijs:.2f} - {tijd} minuten")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in menu:
        prijs, tijd = menu[gerecht]
        bestellingen.append(gerecht)
        print(f"U heeft {gerecht} besteld voor €{prijs:.2f}")
        print(f"Bereidingstijd: {tijd} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


def toon_bestelling():
    print("\n--- Uw bestelling ---")
    totaal = 0

    for gerecht in bestellingen:
        prijs = menu[gerecht][0]
        print(f"{gerecht}: €{prijs:.2f}")
        totaal += prijs

    print(f"Totaal: €{totaal:.2f}")


print("Welkom bij Restaurant JOUWNAAM!")

while True:
    print("\n--- Hoofdmenu ---")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("4 - Toon bestelling tot nu toe")

    keuze = input("Maak een keuze: ")

    if keuze == "1":
        toon_menu()
    elif keuze == "2":
        doe_bestelling()
    elif keuze == "3":
        toon_bestelling()
        print("Bedankt voor uw bestelling!")
        break
    elif keuze == "4":
        toon_bestelling()
    else:
        print("Ongeldige invoer, probeer het opnieuw.")