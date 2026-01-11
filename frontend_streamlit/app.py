import streamlit as st
import requests
from datetime import datetime

# Configuration de l'API
API_BASE_URL = "http://localhost:8000/api"

st.title("Gestion des Marchés Municipaux")

# Fonctions utilitaires
def get_data(endpoint):
    response = requests.get(f"{API_BASE_URL}/{endpoint}/")
    return response.json() if response.status_code == 200 else []

def post_data(endpoint, data):
    response = requests.post(f"{API_BASE_URL}/{endpoint}/", json=data)
    return response

def put_data(endpoint, id, data):
    response = requests.put(f"{API_BASE_URL}/{endpoint}/{id}/", json=data)
    return response

def delete_data(endpoint, id):
    response = requests.delete(f"{API_BASE_URL}/{endpoint}/{id}/")
    return response

# Interfaces pour chaque entité
def places_interface():
    st.header("Gestion des Places")
    places = get_data("places")
    
    # Liste des places
    st.subheader("Liste des Places")
    if places:
        for place in places:
            col1, col2, col3, col4, col5 = st.columns([1,2,1,1,2])
            col1.write(place['numero'])
            col2.write(place['type_place'])
            col3.write(f"{place['superficie']} m²")
            col4.write("Oui" if place['disponible'] else "Non")
            if col5.button("Supprimer", key=f"del_place_{place['id']}"):
                delete_data("places", place['id'])
                st.rerun()
    
    # Ajouter une place
    st.subheader("Ajouter une Place")
    with st.form("add_place"):
        numero = st.number_input("Numéro", min_value=1)
        type_place = st.selectbox("Type", ["Alimentaire", "Artisanat", "Autre"])
        superficie = st.number_input("Superficie (m²)", min_value=0.0)
        disponible = st.checkbox("Disponible", value=True)
        if st.form_submit_button("Ajouter"):
            data = {"numero": numero, "type_place": type_place, "superficie": superficie, "disponible": disponible}
            response = post_data("places", data)
            if response.status_code == 201:
                st.success("Place ajoutée!")
                st.rerun()
            else:
                st.error("Erreur lors de l'ajout")

def commercants_interface():
    st.header("Gestion des Commerçants")
    commercants = get_data("commercants")
    
    # Liste des commerçants
    st.subheader("Liste des Commerçants")
    if commercants:
        for commercant in commercants:
            col1, col2, col3, col4 = st.columns([2,2,2,2])
            col1.write(f"{commercant['user']['first_name']} {commercant['user']['last_name']}")
            col2.write(commercant['activite'])
            col3.write(commercant['user']['email'])
            if col4.button("Supprimer", key=f"del_com_{commercant['id']}"):
                delete_data("commercants", commercant['id'])
                st.rerun()
    
    # Ajouter un commerçant
    st.subheader("Ajouter un Commerçant")
    with st.form("add_commercant"):
        first_name = st.text_input("Prénom")
        last_name = st.text_input("Nom")
        email = st.text_input("Email")
        activite = st.text_input("Activité")
        if st.form_submit_button("Ajouter"):
            # Créer user d'abord (simplifié, normalement via API)
            user_data = {"username": email, "first_name": first_name, "last_name": last_name, "email": email}
            # Note: Pour simplifier, assumons que l'API gère la création d'utilisateur
            data = {"user": user_data, "activite": activite}
            response = post_data("commercants", data)
            if response.status_code == 201:
                st.success("Commerçant ajouté!")
                st.rerun()
            else:
                st.error("Erreur lors de l'ajout")

def taxes_interface():
    st.header("Gestion des Taxes")
    taxes = get_data("taxes")
    
    # Liste des taxes
    st.subheader("Liste des Taxes")
    if taxes:
        for taxe in taxes:
            col1, col2, col3 = st.columns([2,1,2])
            col1.write(taxe['type_taxe'])
            col2.write(f"{taxe['montant_base']} €")
            if col3.button("Supprimer", key=f"del_taxe_{taxe['id']}"):
                delete_data("taxes", taxe['id'])
                st.rerun()
    
    # Ajouter une taxe
    st.subheader("Ajouter une Taxe")
    with st.form("add_taxe"):
        type_taxe = st.selectbox("Type", ["Journalière", "Mensuelle", "Annuelle"])
        montant_base = st.number_input("Montant de base (€)", min_value=0.0)
        if st.form_submit_button("Ajouter"):
            data = {"type_taxe": type_taxe, "montant_base": montant_base}
            response = post_data("taxes", data)
            if response.status_code == 201:
                st.success("Taxe ajoutée!")
                st.rerun()
            else:
                st.error("Erreur lors de l'ajout")

def paiements_interface():
    st.header("Gestion des Paiements")
    paiements = get_data("paiements")
    commercants = get_data("commercants")
    places = get_data("places")
    
    # Liste des paiements
    st.subheader("Liste des Paiements")
    if paiements:
        for paiement in paiements:
            col1, col2, col3, col4, col5 = st.columns([2,1,1,1,2])
            col1.write(f"Commerçant: {paiement['commercant']['user']['first_name']} {paiement['commercant']['user']['last_name']}")
            col2.write(f"Place: {paiement['place']['numero']}")
            col3.write(f"{paiement['montant']} €")
            col4.write(paiement['statut'])
            if col5.button("Supprimer", key=f"del_pai_{paiement['id']}"):
                delete_data("paiements", paiement['id'])
                st.rerun()
    
    # Ajouter un paiement
    st.subheader("Ajouter un Paiement")
    with st.form("add_paiement"):
        commercant_options = {f"{c['user']['first_name']} {c['user']['last_name']}": c['id'] for c in commercants}
        place_options = {f"Place {p['numero']}": p['id'] for p in places}
        commercant_id = st.selectbox("Commerçant", list(commercant_options.keys()))
        place_id = st.selectbox("Place", list(place_options.keys()))
        montant = st.number_input("Montant (€)", min_value=0.0)
        statut = st.selectbox("Statut", ["payé", "impayé", "partiellement payé"])
        if st.form_submit_button("Ajouter"):
            data = {
                "commercant": commercant_options[commercant_id],
                "place": place_options[place_id],
                "montant": montant,
                "statut": statut
            }
            response = post_data("paiements", data)
            if response.status_code == 201:
                st.success("Paiement ajouté!")
                st.rerun()
            else:
                st.error("Erreur lors de l'ajout")

def rapports_interface():
    st.header("Rapports de Recettes")
    
    # Récupérer les données calculées
    response = requests.get(f"{API_BASE_URL}/rapports-recettes/")
    if response.status_code == 200:
        data = response.json()
        st.subheader(f"Total des Recettes: {data['total_recettes']} €")
        st.write(f"Recettes du jour: {data['recettes_today']} €")
        st.write(f"Recettes du mois: {data['recettes_month']} €")
    else:
        st.error("Erreur lors de la récupération des rapports")

# Menu principal
menu = st.sidebar.selectbox("Menu", ["Places", "Commerçants", "Taxes", "Paiements", "Rapports"])

if menu == "Places":
    places_interface()
elif menu == "Commerçants":
    commercants_interface()
elif menu == "Taxes":
    taxes_interface()
elif menu == "Paiements":
    paiements_interface()
elif menu == "Rapports":
    rapports_interface()

st.sidebar.markdown("---")
st.sidebar.write("Assurez-vous que le serveur Django est lancé sur http://localhost:8000")