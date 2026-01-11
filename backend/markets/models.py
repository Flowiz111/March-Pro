from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Place(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    type_place = models.CharField(max_length=50, choices=[('alimentaire', 'Alimentaire'), ('artisanat', 'Artisanat'), ('autre', 'Autre')])
    superficie = models.DecimalField(max_digits=10, decimal_places=2)  # en m²
    disponible = models.BooleanField(default=True)
    localisation = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Place {self.numero}"

class Commercant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    activite = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    date_inscription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

class Taxe(models.Model):
    type_taxe = models.CharField(max_length=50, choices=[('journaliere', 'Journalière'), ('mensuelle', 'Mensuelle'), ('annuelle', 'Annuelle')])
    montant_base = models.DecimalField(max_digits=10, decimal_places=2)
    regles_calcul = models.TextField(blank=True)  # JSON ou description

    def __str__(self):
        return f"{self.type_taxe} - {self.montant_base}€"

class Paiement(models.Model):
    commercant = models.ForeignKey(Commercant, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_paiement = models.DateTimeField(auto_now_add=True)
    statut = models.CharField(max_length=20, choices=[('paye', 'Payé'), ('impaye', 'Impayé'), ('partiellement_paye', 'Partiellement Payé')])
    mode_paiement = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"Paiement {self.id} - {self.statut}"

class Rapport(models.Model):
    type_rapport = models.CharField(max_length=50, choices=[('journalier', 'Journalier'), ('mensuel', 'Mensuel'), ('annuel', 'Annuel')])
    periode = models.DateField()
    total_recettes = models.DecimalField(max_digits=15, decimal_places=2)
    details = models.JSONField()  # Pour stocker des données JSON

    def __str__(self):
        return f"Rapport {self.type_rapport} - {self.periode}"
