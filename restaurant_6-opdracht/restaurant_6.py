menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 5)
}

bestellingen = []

uitverkocht = {"soep", "ijs"}


def toon_menu():
    print("\n--- Menukaart ---")
    for gerecht, (prijs, tijd) in menu.items():
        if gerecht in uitverkocht:
            print(f"{gerecht}: €{prijs:.2f} - UITVERKOCHT")
        else:
            print(f"{gerecht}: €{prijs:.2f} - {tijd} minuten")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in uitverkocht:
        print("Sorry, dit gerecht is uitverkocht.")
        return

    if gerecht in menu:
        prijs, tijd = menu[gerecht]

        try:
            aantal = int(input("Hoeveel porties wilt u? "))
        except ValueError:
            print("Ongeldig aantal.")
            return

        if aantal <= 0:
            print("Ongeldig aantal.")
            return

        for i in range(aantal):
            bestellingen.append(gerecht)

        print(f"U heeft {aantal}x {gerecht} besteld.")
        print(f"Prijs: €{prijs * aantal:.2f}")
        print(f"Bereidingstijd per portie: {tijd} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


def toon_bestelling():
    print("\n--- Uw bestelling ---")
    totaal = 0

    for gerecht in menu:
        aantal = bestellingen.count(gerecht)

        if aantal > 0:
            prijs = menu[gerecht][0] * aantal
            print(f"{aantal}x {gerecht}: €{prijs:.2f}")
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