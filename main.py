import pulp

# Définition du problème à résoudre.
numEtudiant = 22504760
for m in (5, 4, 3, 6, 7):
    print(f"num % {m} = {numEtudiant % m}")
    # Obtenu → 0 0 2 2 5

largeurTotalePapier = 245
largeurs = {"A": 90,
            "B": 80,
            "C": 65,
            "D": 63,
            "E": 57}

largeurTotalePapierTP2 = 215
largeursTP2 = {"A": 95, "B": 85, "C": 60, "D": 75}

def trouverPlanDeDecoupe(bandes,tailleRouleau):

    planDeDecoupe = []
    noms = list(bandes.keys())


    while bandes:
        i = 0
        if bandes[noms[i]] + bandes[noms[i + 1]] <= tailleRouleau:
            planDeDecoupe.append([noms[0],noms[1]])


    return planDeDecoupe

def completerPlan(planEnCours,tailleRouleau,bandes):
    planEnCours





print(trouverPlanDeDecoupe(largeursTP2,largeurTotalePapierTP2))


