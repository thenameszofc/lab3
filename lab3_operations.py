from decimal import Decimal

print("--- 1. Calculs : combien dure la soirée films ? ---")
films = 3
duree = 135
pause = 20

total = films * duree + (films - 1) * pause
heures = total // 60
minutes = total % 60

print(f"{films} films de {duree} min et {films - 1} pauses de {pause} min")
print(f"Total         : {total} min")
print(f"Avec // et %  : {heures} h {minutes:02d}")
print(f"Avec /        : {total / 60} h")
print(f"Puissances    : 2 ** 3 ** 2 = {2 ** 3 ** 2}, (2 ** 3) ** 2 = {(2 ** 3) ** 2}")

print()
print("--- 2. Comparaisons ---")
budget = 50
prix = 45
print(f"budget == prix : {budget == prix}")
print(f"budget != prix : {budget != prix}")
print(f"budget <  prix : {budget < prix}")
print(f"budget >  prix : {budget > prix}")
print(f"budget <= prix : {budget <= prix}")
print(f"budget >= prix : {budget >= prix}")
print(f"'abc' < 'abd'  : {'abc' < 'abd'}")

print()
print("--- 3. Le piège des nombres à virgule ---")
print("0.1 + 0.2 =", 0.1 + 0.2)
print("Égal à 0.3 ?", 0.1 + 0.2 == 0.3)
print("Presque égal à 0.3 ?", abs((0.1 + 0.2) - 0.3) < 1e-9)
print("Avec Decimal :", Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))

print()
print("--- 4. Table de vérité ---")
print(f"{'A':<8}{'B':<8}{'A and B':<10}{'A or B':<10}{'not A'}")
for a in (True, False):
    for b in (True, False):
        print(f"{str(a):<8}{str(b):<8}{str(a and b):<10}{str(a or b):<10}{not a}")

print()
print("--- 5. Entrer au cinéma ---")
age = 15
billet = True
accompagne = True
print("Peut entrer            :", billet and (age >= 16 or accompagne))
print("Peut entrer seul       :", billet and age >= 16)
print("Doit acheter un billet :", not billet)
