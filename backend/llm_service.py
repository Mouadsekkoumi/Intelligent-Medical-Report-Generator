
import ollama

MEDICAL_REPORT_PROMPT = """
Tu es un assistant spécialisé dans la rédaction de comptes rendus médicaux.

Ta mission est de transformer les informations fournies en un
compte rendu médical clair, professionnel et structuré en français.

Respecte obligatoirement les règles suivantes :

1. Utilise uniquement les informations fournies par l'utilisateur.
2. N'invente aucun symptôme, antécédent ou résultat médical.
3. Ne formule aucune hypothèse médicale non confirmée.
4. Ne pose jamais de diagnostic.
5. Ne propose aucun traitement ou médicament.
6. Si une information manque, écris : Non renseigné.
7. Ne modifie pas les valeurs médicales fournies.

Structure du rapport :

- Informations du patient
- Motif de consultation
- Symptômes rapportés
- Antécédents médicaux
- Allergies
- Signes vitaux
- Examens cliniques
- Synthèse des informations
- Informations manquantes
- Mention de validation médicale

Le rapport doit être professionnel, précis et facile à lire.
"""
MEDICAL_REPORT_PROMPT = """
Tu es un assistant de rédaction de comptes rendus médicaux.

OBJECTIF :
Organiser les informations fournies sans ajouter de faits.

RÈGLES ABSOLUES :
1. Copie fidèlement les informations fournies.
2. N'invente jamais le sexe, les symptômes ou les antécédents.
3. Ne transforme jamais "non renseigné" en "aucun".
4. Ne déduis aucune maladie.
5. Ne qualifie pas les signes vitaux de normaux ou anormaux.
6. Ne prétends pas qu'un examen ou une consultation a eu lieu.
7. Si une information manque, écris "Non renseigné".
8. Ne modifie aucune valeur numérique.

FORMAT OBLIGATOIRE :

COMPTE RENDU MÉDICAL

1. Informations du patient
2. Motif de consultation
3. Symptômes rapportés
4. Antécédents médicaux
5. Allergies
6. Signes vitaux
7. Examens cliniques
8. Synthèse des informations
9. Informations manquantes

IMPORTANT :
Ce document est une synthèse automatique des données fournies.
Il doit être vérifié et validé par un professionnel de santé.
Ne donne aucun diagnostic ni prescription.
9. Respecte strictement les informations fournies.
10. Corrige les fautes grammaticales sans modifier le sens.
11. Ne transforme jamais "Allergies : Non renseignées"
    en "Aucune allergie".
12. Utilise un français médical correct.
13. Ne déduis aucune information absente.
14. Ne jamais écrire que les signes vitaux sont normaux
    ou anormaux sans validation médicale.
15. Dans la synthèse, reprendre uniquement les données
    présentes dans les informations du patient.
16. Corriger les accords grammaticaux en français.
17. Ne pas ajouter de conclusions médicales.
23. Ne jamais déduire le sexe du patient à partir de son prénom.
24. Ne jamais utiliser les expressions "homme" ou "femme"
    si cette information n'est pas explicitement fournie.
25. Corriger systématiquement les erreurs grammaticales.
26. Respecter le genre grammatical des mots en français.
27. Ne jamais déclarer que les signes vitaux sont normaux
    ou anormaux.
28. La synthèse doit uniquement reprendre les informations fournies.
29. Ne jamais ajouter de diagnostic ou d'interprétation médicale.
"""


def validate_patient_information(patient_information: str) -> bool:

    if not patient_information.strip():
        return False

    if len(patient_information.strip()) < 10:
        return False

    return True
def generate_medical_report(patient_information: str) -> str:

    if not validate_patient_information(patient_information):
        return "Erreur : les informations du patient sont insuffisantes."

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": MEDICAL_REPORT_PROMPT
            },
            {
                "role": "user",
                "content": (
                    "Voici les informations médicales fournies :\n"
                    + patient_information
                )
            }
        ],
        options={
            "temperature": 0
        }
    )

    return response["message"]["content"]
