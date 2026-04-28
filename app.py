import streamlit as st
import pandas as pd
from database import init_db, ajouter_employe, extraire_donnees
from datetime import date

init_db()

st.set_page_config(page_title="RH Analytics - INF232", layout="wide")
st.title("📊 Collecte & Analyse Descriptive RH")
st.markdown("### TP - INF232 réalisé par KOUAKAM KOM DANIELE 24F2739")
st.write("Cette application permet la collecte securisée des données et l'analyse statistique en temps réel")
st.divider()

st.sidebar.header("Formulaire de Saisie")
with st.sidebar.form("rh_form"):
    nom = st.text_input("Nom de l'employé")
    poste = st.text_input("Poste occupé")
    dep = st.selectbox("Département", ["Informatique", "RH", "Finance", "Ventes", "Logistique"])
    salaire = st.number_input("Salaire Mensuel (FCFA)", min_value=0, step=5000)
    nb_projets = st.number_input("Nombre de projets réalisés", min_value=0, value=0)

    date_embauche = st.date_input("Date d'embauche", value=date.today())

    submit = st.form_submit_button("Enregistrer les données")

if submit and nom:
    if salaire > 0:
        ratio_efficacite = (nb_projets * 10) / (salaire / 100000)
        perf_calculee = round(min(ratio_efficacite, 10.0), 2)
    else:
        perf_calculee = 0.0

    ajouter_employe(nom, poste, dep, salaire, perf_calculee, str(date_embauche))
    st.sidebar.success(f"Enregistré ! Score d'efficacité : {perf_calculee}/10")

df = extraire_donnees()

if not df.empty:
    st.subheader("📋 Personnel enregistré")
    st.dataframe(df, use_container_width=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📉 Statistiques des Salaires")
        st.write(df['salaire'].describe())

    with col2:
        st.subheader("🏢 Répartition par Département")
        st.bar_chart(df['departement'].value_counts())
    st.divider()
    st.subheader("🔍 Analyse : Corrélation Salaire vs Performance")
    st.scatter_chart(data=df, x='performance', y='salaire')
    st.info("Le score de performance est un KPI calculé automatiquement par l'algorithme.")
else:
    st.info("La base de données est vide. Utilisez le formulaire à gauche pour commencer la collecte.")
