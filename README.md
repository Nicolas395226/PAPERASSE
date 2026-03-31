# Paperasse

Assistant juridique intelligent pour la recherche dans le droit francais.

## Presentation

**Paperasse** est un outil qui simplifie l'acces aux textes juridiques francais en s'appuyant sur les donnees de [Legifrance](https://www.legifrance.gouv.fr/). Il permet de rechercher, consulter et analyser :

- **Les codes juridiques** (Code civil, Code penal, Code du travail, etc.)
- **La jurisprudence** (decisions judiciaires, administratives, constitutionnelles, financieres, CNIL)
- **Le Journal Officiel (JORF)** (publications, textes par emetteur ou nature)
- **Les conventions collectives**
- **Les textes consolides**

## Fonctionnalites

| Fonctionnalite | Description |
|---|---|
| Recherche dans les codes | Rechercher des articles dans n'importe quel code juridique francais |
| Jurisprudence judiciaire | Trouver des decisions de la Cour de cassation, cours d'appel, etc. |
| Jurisprudence administrative | Rechercher des decisions du Conseil d'Etat, cours administratives |
| Decisions constitutionnelles | Consulter les decisions du Conseil constitutionnel |
| Decisions CNIL | Rechercher les deliberations et sanctions de la CNIL |
| Journal Officiel | Consulter les dernieres publications au JORF |
| Conventions collectives | Rechercher dans les conventions collectives nationales |

## Installation

```bash
git clone https://github.com/nicolas395226/paperasse.git
cd paperasse
pip install -r requirements.txt
```

## Utilisation

```python
from paperasse import recherche

# Rechercher un article dans le Code civil
resultats = recherche.dans_code("Code civil", "responsabilite contractuelle")

# Rechercher de la jurisprudence
decisions = recherche.jurisprudence("trouble anormal de voisinage")
```

## Structure du projet

```
paperasse/
    __init__.py          # Point d'entree du package
    recherche.py         # Fonctions de recherche dans les sources juridiques
    models.py            # Modeles de donnees (articles, decisions, textes)
    formatage.py         # Mise en forme des resultats
requirements.txt         # Dependances Python
```

## Licence

MIT
