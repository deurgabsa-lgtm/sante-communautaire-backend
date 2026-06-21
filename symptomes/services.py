import json
import os
from django.conf import settings


def charger_base_medicale():
    chemin = os.path.join(settings.BASE_DIR, 'base_medicale.json')
    with open(chemin, 'r', encoding='utf-8') as f:
        return json.load(f)


def obtenir_recommandation(symptomes_observes):
    base     = charger_base_medicale()
    resultats = []

    # Normaliser les symptômes saisis
    symptomes_lower = [s.lower().strip() for s in symptomes_observes]

    for maladie in base:
        score = 0
        matches = []
        for synonyme in maladie['synonymes_symptomes']:
            syn_lower = synonyme.lower()
            for s in symptomes_lower:
                if syn_lower in s or s in syn_lower:
                    score += 1
                    matches.append(synonyme)
                    break

        if score > 0:
            resultats.append({
                'maladie':  maladie['nom'],
                'action':   maladie['action'],
                'urgence':  maladie['urgence'],
                'score':    score,
                'total':    len(maladie['synonymes_symptomes']),
                'matches':  matches,
            })

    # Trier par score décroissant, puis par urgence
    ordre_urgence = {'Urgence': 4, 'Haute': 3, 'Moyenne': 2, 'Faible': 1}
    resultats.sort(
        key=lambda x: (x['score'], ordre_urgence.get(x['urgence'], 0)),
        reverse=True
    )
    return resultats[:5]  # Retourner les 5 meilleures correspondances
