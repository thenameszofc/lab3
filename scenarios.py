from mini_reduction import calcul_reduction

scenarios = [
    (80, False, 0, "", 80.00),
    (80, True, 0, "", 72.00),
    (80, False, 5, "", 68.00),
    (80, True, 5, "", 60.00),
    (150, False, 0, "", 145.00),
    (150, True, 0, "", 130.00),
    (150, False, 5, "", 122.50),
    (150, True, 5, "", 107.50),
    (100, False, 4, "", 100.00),
    (80, False, 0, "PROMO10", 72.00),
]

print(f"{'Prix':>6}  {'Étudiant':<9} {'Fidélité':<9} {'Code':<8} {'Obtenu':>8} {'Attendu':>8}")

erreurs = 0
for prix, etudiant, fidelite, code, attendu in scenarios:
    obtenu = prix - calcul_reduction(prix, etudiant, fidelite, code)
    correct = abs(obtenu - attendu) < 1e-9
    if not correct:
        erreurs += 1
    print(
        f"{prix:>6}  {'oui' if etudiant else 'non':<9} {f'{fidelite} ans':<9} {code or '-':<8}"
        f" {obtenu:>8.2f} {attendu:>8.2f}  {'OK' if correct else 'ERREUR'}"
    )

print()
print(f"{len(scenarios) - erreurs} scénario(s) sur {len(scenarios)} corrects")
