import os
import django
import sys

# Ajouter le chemin du projet
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'marchepro.settings')
django.setup()

from markets.models import Place, Commercant, Taxe, Paiement
from django.contrib.auth.models import User

# Créer des données de test
def populate():
    # Utilisateur
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={'first_name': 'Jean', 'last_name': 'Dupont', 'email': 'jean@example.com'}
    )
    
    # Place
    place, created = Place.objects.get_or_create(
        numero=1,
        defaults={'type_place': 'Alimentaire', 'superficie': 10.0, 'disponible': True}
    )
    
    # Commerçant
    commercant, created = Commercant.objects.get_or_create(
        user=user,
        defaults={'activite': 'Boulangerie'}
    )
    
    # Taxe
    taxe, created = Taxe.objects.get_or_create(
        type_taxe='Journalière',
        defaults={'montant_base': 50.0}
    )
    
    # Paiement
    paiement, created = Paiement.objects.get_or_create(
        commercant=commercant,
        place=place,
        defaults={'montant': 50.0, 'statut': 'payé'}
    )
    
    print("Données de test créées avec succès!")

if __name__ == '__main__':
    populate()