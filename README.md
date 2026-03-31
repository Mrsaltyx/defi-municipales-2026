# Défi Municipales 2026

Projet d'analyse des données des élections municipales françaises de 2026.

## Objectifs

Ce projet propose deux défis d'analyse à partir des résultats officiels du premier tour :

1. **Défi 1 – Résultats par territoires** : cartographie et comparaison des résultats électoraux selon les communes, départements et régions.
2. **Défi 2 – Profil des élus** : analyse sociologique des candidats élus au premier tour (parité, âge, étiquette politique, etc.).

## Structure du projet

```
defi-municipales-2026/
├── data/
│   ├── raw/          # Données brutes téléchargées (non versionnées)
│   └── processed/    # Données nettoyées et transformées
├── notebooks/
│   ├── 01_acquisition_donnees.ipynb
│   ├── 02_nettoyage_preparation.ipynb
│   ├── 03_defi1_resultats_territoires.ipynb
│   └── 04_defi2_profil_elus.ipynb
├── src/
│   ├── __init__.py       # Chemins du projet
│   ├── download_data.py  # Téléchargement des données depuis data.gouv.fr
│   └── clean_data.py     # Fonctions de nettoyage et transformation
├── requirements.txt
└── README.md
```

## Sources de données

Les données proviennent de [data.gouv.fr](https://www.data.gouv.fr) :

- **Résultats des municipales 2026** – résultats par commune, bureau de vote et candidats élus au premier tour (métropole, arrondissements PLM, Polynésie).
- **Répertoire National des Élus (RNE)** – conseillers municipaux, maires, conseillers communautaires, etc.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

### 1. Télécharger les données

```bash
python src/download_data.py
```

Les fichiers CSV sont téléchargés dans `data/raw/` (dossier ignoré par git).

### 2. Exécuter les notebooks

Lancez Jupyter et ouvrez les notebooks dans l'ordre numéroté :

```bash
jupyter notebook
```

## Prérequis

- Python 3.12+
- Voir `requirements.txt` pour les dépendances Python
