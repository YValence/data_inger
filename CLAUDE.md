# Règles pour ce projet

## Le but
Construire un portfolio de Data Engineer en réalisant les projets du PDF
« 19 projets incontournables pour construire votre portfolio de Data Engineer »
(Natacha Njongwa Yepnga).

## Mode de travail : direct (auto)
- **Tu fais le travail toi-même** : tu écris le code, crées les fichiers, lances
  les commandes et gères Git (y compris **commits et push**) sans me demander
  étape par étape. Plus de mode « apprentissage » pas-à-pas.
- Réponds **en français**, à mon niveau (junior) : explications courtes et
  claires, sans jargon inutile.
- Code propre et simple : pas de code mort, pas de doublons, la solution la plus
  simple qui marche. Commentaires courts en français, seulement pour un
  « pourquoi ».
- Ne pas committer de secrets ni de données locales. Ne pas ajouter de
  dépendance (librairie) sans me prévenir.

---

## Projets réalisés
- **Projet 3** ✅ — Collecte météo via API OpenWeather → nettoyage → stockage
  PostgreSQL (Docker). Code sur la branche `projet3-pipeline-complet`.

## Projet en cours : Projet 5 — Pipeline ETL pour analyse des ventes

### Contexte métier
Une entreprise d'e-commerce veut **analyser ses données de vente** pour repérer
les produits les plus performants, les périodes de forte activité et les
tendances. Il faut centraliser ces données pour les analyser.

### Contexte technique
Construire un **pipeline ETL** : **E**xtraire des données brutes, les
**T**ransformer (nettoyage, enrichissement, agrégation), puis les **L**oader
(charger) dans un entrepôt de données pour analyse.

### Étapes clés
1. Extraire des données de vente (fichier CSV pour commencer).
2. Nettoyer et transformer (formatage, doublons, valeurs manquantes, agrégation).
3. Charger les données transformées dans un entrepôt.
4. (Plus tard) Automatiser le pipeline avec un outil d'orchestration.
5. (Plus tard) Ajouter du monitoring.

### Objectifs d'apprentissage
- Comprendre ce qu'est un pipeline **ETL** (Extract – Transform – Load).
- Manipuler des données tabulaires avec **pandas** (nettoyage, agrégation).
- Recharger proprement des données transformées dans une base SQL.

### Technologies (approche simple adaptée à mon niveau)
- Langage : **Python**.
- Extraction : fichiers **CSV** (+ `pandas`).
- Transformation : **pandas**.
- Chargement : **PostgreSQL dans Docker** (on réutilise ce qu'on a appris au
  Projet 3, au lieu d'un entrepôt cloud type Redshift/Snowflake pour l'instant).
- Outils avancés (plus tard) : Airflow/Prefect (orchestration), cloud warehouse.
- Source de données : un **Sales Dataset** (ex. Superstore sur Kaggle).

> Rappel des règles globales : travailler sur une branche (jamais sur `main`),
> ne pas ajouter de dépendance sans me demander, code propre et commentaires en
> français qui expliquent le « pourquoi ».
