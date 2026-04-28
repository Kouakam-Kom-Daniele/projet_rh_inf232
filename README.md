# 📊 RH Analytics & Performance Predictor

## 🎯 Objectif du projet
Développement d'une application simplifiée pour la gestion des ressources humaines.
Ce projet s'inscrit dans le cadre du TP de l'UE **INF 232 EC2:(Analyse de données)** et vise à mettre en pratique les concepts de collecte, de stockage et de modélisation statistique.

## 🚀 Fonctionnalités Détaillées

### 1. Collecte et Persistance des Données
- **Formulaire de saisie dynamique** : Capture des attributs clés (Nom, Poste, Département, Salaire mensuel).
- **Gestion des Projets** : Module permettant de saisir le volume de travail réalisé pour affiner l'analyse de performance.
- **Base de données relationnelle** : Utilisation de **SQLite3** pour un stockage structuré et robuste, garantissant l'intégrité des données même après fermeture de l'application.

### 2. Algorithme de Scoring (KPI Performance)
L'application intègre un moteur de calcul automatique qui évalue chaque employé sur une échelle de 0 à 10. 
- **Logique métier** : La performance est calculée comme un ratio d'efficacité (Projets réalisés par tranche de salaire).
- **Automatisation** : Le score est généré instantanément lors de la soumission du formulaire, évitant les biais de saisie manuelle.

### 3. Analyse Statistique et Régression (EC2)
Conformément au programme de Licence 2, l'application propose un volet analytique :
- **Analyse Descriptive** : Visualisation de la répartition par département et statistiques sur la masse salariale.
- **Régression Linéaire Simple** : Modélisation de la relation entre le **Salaire** (variable indépendante) et la **Performance** (variable dépendante) via un nuage de points et une droite de tendance.

## 🛠️ Stack Technique
- **Backend** : Python 3.10+
- **Interface** : Streamlit (Framework réactif)
- **Data Science** : Pandas & Plotly (pour la visualisation)
- **Database** : SQLite3
- **Déploiement** : Streamlit Community Cloud (compatible Mobile/Desktop)

## 🔧 Installation
1. Cloner le repo : `git clone https://github.com/TON_PSEUDO/tp-inf232-rh.git`
2. Installer les dépendances : `pip install -r requirements.txt`
3. Lancer : `streamlit run app.py`

---
**Auteur :** KOUAKAM KOM DANIÈLE 24F2739 (Étudiante en INFO L2)
**Institution :** Université de Yaoundé I 
