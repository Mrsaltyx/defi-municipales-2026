# Défi Municipales 2026 — Résultats & Élus

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Licence Ouverte](https://img.shields.io/badge/data-Licence%20Ouverte%20v2.0-green.svg)](https://www.etalab.gouv.fr/licence-ouverte-open-licence/)
[![GitHub stars](https://img.shields.io/github/stars/Mrsaltyx/defi-municipales-2026)](https://github.com/Mrsaltyx/defi-municipales-2026)

Analyse des résultats du premier tour des élections municipales françaises de 2026 : dynamiques électorales territoriales et profil sociologique de la nouvelle mandature.

## Ce que fait le projet

- **Analyse territoriale** : cartographie des scores et comparaison des performances électorales à l'échelle des communes, départements et régions.
- **Sociologie des élus** : profil des candidats élus dès le premier tour (parité, pyramide des âges, CSP, étiquettes politiques).
- Pipeline de données reproductible : acquisition automatisée, nettoyage, jointures RNE + résultats, analyses documentées en notebooks.

## Sources de données

Toutes les données brutes proviennent de la plateforme nationale data.gouv.fr :

- Résultats des municipales 2026 : scores par commune, bureau de vote et listes (Métropole, PLM, Outre-mer).
- Répertoire National des Élus (RNE) : conseillers municipaux, maires et conseillers communautaires.
- Référentiels géographiques : contours des communes et départements (IGN / France-GeoJSON).

## Prérequis

- Python 3.12 ou plus récent

## Installation

```bash
git clone https://github.com/Mrsaltyx/defi-municipales-2026.git
cd defi-municipales-2026

python -m venv .venv
source .venv/bin/activate  # Windows : .venv\Scripts\activate

pip install -r requirements.txt
```

## Utilisation

Récupérer les derniers jeux de données officiels :

```bash
python src/download_data.py
```

Puis exécuter les notebooks dans l'ordre :

```bash
jupyter notebook
```

## Structure du projet

```text
defi-municipales-2026/
  data/
    raw/                                  # Données brutes data.gouv.fr (non versionnées)
    processed/                            # Datasets nettoyés, prêts pour l'analyse
  notebooks/
    01_acquisition_donnees.ipynb          # Pipeline de téléchargement
    02_nettoyage_preparation.ipynb        # Clean & join (RNE + résultats)
    03_defi1_resultats_territoires.ipynb  # Visualisations géographiques
    04_defi2_profil_elus.ipynb            # Statistiques descriptives & démographie
  src/
    download_data.py                      # Automatisation des imports
    clean_data.py                         # Fonctions de processing
  requirements.txt
```

## Licence

Projet développé dans le cadre du suivi des élections municipales 2026.
Données sous Licence Ouverte / Open Licence v2.0 (source : data.gouv.fr).
