CODES = {"PROMO10": 0.10, "RENTREE": 0.05}


def calcul_reduction(prix, etudiant, fidelite, code=""):
    reduction = 0.0

    if etudiant:
        reduction += prix * 0.10
    if fidelite >= 5:
        reduction += prix * 0.15
    if code in CODES:
        reduction += prix * CODES[code]
    if prix > 100:
        reduction += 5

    if reduction > prix:
        reduction = prix

    return reduction


if __name__ == "__main__":
    print("CAISSE (Entrée sans prix pour fermer)")
    recette = 0.0
    clients = 0

    while True:
        print()
        saisie = input("Prix du produit (€) : ").strip().replace(",", ".")
        if saisie == "":
            break

        try:
            prix = float(saisie)
            fidelite = int(input("Fidélité (en années) : "))
        except ValueError:
            print("Saisie invalide, on recommence.")
            continue

        if prix <= 0 or fidelite < 0:
            print("Le prix doit être supérieur à 0 et la fidélité ne peut pas être négative.")
            continue

        etudiant = input("Êtes-vous étudiant ? (o/n) ").strip().lower() == "o"
        code = input("Code promo (ou Entrée) : ").strip().upper()
        if code and code not in CODES:
            print("Code inconnu, il est ignoré.")

        reduction = calcul_reduction(prix, etudiant, fidelite, code)
        prix_final = prix - reduction
        recette += prix_final
        clients += 1

        print(f"Réduction totale : {reduction:.2f} €")
        print(f"Prix final : {prix_final:.2f} €")

    print(f"Caisse fermée : {clients} client(s), {recette:.2f} € encaissés.")
