import requests
import os
from pathlib import Path

BASE_URL = "https://www.data.gouv.fr/api/1/datasets"

DATASETS = {
    "resultats_municipales_2026": {
        "dataset_id": "elections-municipales-2026-resultats-du-premier-tour",
        "resources": [
            {
                "id": "4feeef01-24f7-4d5a-914f-8aa806f31ec2",
                "filename": "municipales_2026_resultats_communes.csv",
                "title": "Municipales 2026 - Resultats par communes (14 MB)",
            },
            {
                "id": "1428132c-ad5e-437e-a928-7c2a254e40eb",
                "filename": "municipales_2026_resultats_bv_par_communes.csv",
                "title": "Municipales 2026 - Resultats BV par communes (37 MB)",
            },
            {
                "id": "bc9bca84-beb4-4525-b79a-23ecca48d86e",
                "filename": "municipales_2026_elus_tour1.csv",
                "title": "Municipales 2026 - Candidats elus au 1er tour (34 MB)",
            },
            {
                "id": "46a6a820-f9fa-42ab-9486-f536568a1350",
                "filename": "arrondissements_2026_resultats_secteurs.csv",
                "title": "Arrondissements PLM 2026 - Resultats secteurs (33 KB)",
            },
            {
                "id": "ce7bfb80-cb17-4024-b5b9-fbc011e7c7f0",
                "filename": "arrondissements_2026_resultats_bv_secteurs.csv",
                "title": "Arrondissements PLM 2026 - Resultats BV par secteurs (1.5 MB)",
            },
            {
                "id": "e9b07817-433c-4c26-afb3-5bf1304622e2",
                "filename": "arrondissements_2026_elus_tour1.csv",
                "title": "Arrondissements PLM 2026 - Candidats elus (12 KB)",
            },
            {
                "id": "c8e2db9c-b994-4c5c-989b-a9055f321e30",
                "filename": "polynesie_2026_resultats_communes.csv",
                "title": "Polynesie 2026 - Resultats communes (9 KB)",
            },
            {
                "id": "f582482f-60f6-4392-bc87-97045fce41d5",
                "filename": "polynesie_2026_resultats_bv_communes.csv",
                "title": "Polynesie 2026 - Resultats BV par communes (281 KB)",
            },
            {
                "id": "b9e9602f-f3c2-4cd2-afd3-534df9751998",
                "filename": "polynesie_2026_elus_tour1.csv",
                "title": "Polynesie 2026 - Candidats elus (51 KB)",
            },
        ],
    },
    "repertoire_national_elus": {
        "dataset_id": "repertoire-national-des-elus-1",
        "resources": [
            {
                "id": "3b6b2281-b9d9-4959-ae9d-c2c166dff118",
                "filename": "rne_conseillers_arrondissement.csv",
                "title": "Conseillers d'arrondissement (sep=;)  (173 KB)",
            },
            {
                "id": "d5f400de-ae3f-4966-8cb6-a85c70c6c24a",
                "filename": "rne_conseillers_municipaux.csv",
                "title": "Conseillers municipaux (sep=;) (61 MB)",
            },
            {
                "id": "41d95d7d-b172-4636-ac44-32656367cdc7",
                "filename": "rne_conseillers_communautaires.csv",
                "title": "Conseillers communautaires (sep=;) (10 MB)",
            },
            {
                "id": "601ef073-d986-4582-8e1a-ed14dc857fba",
                "filename": "rne_conseillers_departementaux.csv",
                "title": "Conseillers departementaux (sep=;) (534 KB)",
            },
            {
                "id": "430e13f9-834b-4411-a1a8-da0b4b6e715c",
                "filename": "rne_conseillers_regionaux.csv",
                "title": "Conseillers regionaux (sep=;) (219 KB)",
            },
            {
                "id": "a595be27-cfab-4810-b9d4-22e193bffe35",
                "filename": "rne_collectivites_statut_particulier.csv",
                "title": "Collectivites statut particulier (sep=;) (86 KB)",
            },
            {
                "id": "70957bb0-f19f-40c5-b97b-90b3d4d71f9e",
                "filename": "rne_deputes_europeens.csv",
                "title": "Deputes europeens (sep=;) (6 KB)",
            },
            {
                "id": "b78f8945-509f-4609-a4a7-3048b8370479",
                "filename": "rne_senateurs.csv",
                "title": "Senateurs (sep=;) (35 KB)",
            },
            {
                "id": "1ac42ff4-1336-44f8-a221-832039dbc142",
                "filename": "rne_deputes.csv",
                "title": "Deputes (sep=;) (73 KB)",
            },
            {
                "id": "2876a346-d50c-4911-934e-19ee07b0e503",
                "filename": "rne_maires.csv",
                "title": "Maires (sep=;) (4 MB)",
            },
            {
                "id": "84949a7b-53e0-4d78-9a66-8446f5ab6ad4",
                "filename": "rne_conseillers_francais_etranger.csv",
                "title": "Conseillers des Francais de l'etranger (sep=;) (77 KB)",
            },
            {
                "id": "41cea915-fa63-46f2-825f-97fa354a26bc",
                "filename": "rne_assemblee_francais_etranger.csv",
                "title": "Assemblee des Francais de l'etranger (sep=;) (11 KB)",
            },
        ],
    },
}


def download_file(url: str, dest: Path) -> None:
    print(f"  Downloading {dest.name} ...")
    response = requests.get(url, stream=True, timeout=120)
    response.raise_for_status()
    total = int(response.headers.get("content-length", 0))
    downloaded = 0
    with open(dest, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
            downloaded += len(chunk)
            if total > 0:
                pct = downloaded / total * 100
                print(f"\r  {pct:5.1f}%", end="", flush=True)
    print(f"\r  OK - {dest.stat().st_size / 1_048_576:.1f} MB")


def download_dataset(dataset_key: str, raw_dir: Path) -> None:
    dataset = DATASETS[dataset_key]
    print(f"\n=== {dataset_key} ===")
    for res in dataset["resources"]:
        url = f"https://www.data.gouv.fr/api/1/datasets/r/{res['id']}"
        dest = raw_dir / res["filename"]
        if dest.exists():
            print(f"  SKIP (exists) {dest.name}")
            continue
        try:
            download_file(url, dest)
        except requests.RequestException as e:
            print(f"  ERROR: {e}")


def main():
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    for dataset_key in DATASETS:
        download_dataset(dataset_key, raw_dir)

    print("\n=== Telechargement termine ===")
    print(f"Fichiers dans {raw_dir}:")
    for f in sorted(raw_dir.glob("*.csv")):
        print(f"  {f.name}: {f.stat().st_size / 1_048_576:.1f} MB")


if __name__ == "__main__":
    main()
