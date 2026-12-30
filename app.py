# Version de demonstration : lit des fichiers CSV exportes d'Oracle
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Comptoir Control Tower", layout="wide")
st.title("Comptoir Control Tower")
st.caption("Version de démonstration : données exportées d'Oracle, non mises à jour en direct.")

dossier = Path(__file__).parent
try:
    journal = pd.read_csv(dossier / "journal.csv")
    rfm = pd.read_csv(dossier / "rfm.csv")
    paniers = pd.read_csv(dossier / "paniers.csv")
except FileNotFoundError as erreur:
    st.error(f"Fichier CSV manquant : {erreur.filename}")
    st.stop()

sante, clients, produits = st.tabs(["Santé de l'entrepôt", "Segments clients", "Paniers associés"])

with sante:
    controles = journal[journal["NOM_JOB"] == "Reconciliation"]
    if controles.empty:
        st.warning("Aucune réconciliation enregistrée.")
    else:
        dernier = controles.iloc[0]
        message = (f"Dernière réconciliation : {dernier['STATUT']} "
                   f"({dernier['DEBUT']}). {dernier['MESSAGE']}")
        if dernier["STATUT"] == "OK":
            st.success(message)
        else:
            st.error(message)
    st.dataframe(journal, hide_index=True)

with clients:
    st.bar_chart(rfm["SEGMENT"].value_counts())
    choix = st.selectbox("Segment", sorted(rfm["SEGMENT"].unique()))
    st.dataframe(rfm[rfm["SEGMENT"] == choix].sort_values("TOTAL", ascending=False),
                 hide_index=True)

with produits:
    st.write("Les paires les plus fréquentes restent rares : à lire avec prudence.")
    st.dataframe(paniers, hide_index=True)
