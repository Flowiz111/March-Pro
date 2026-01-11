from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Place, Commercant, Taxe, Paiement, Rapport
from .serializers import PlaceSerializer, CommercantSerializer, TaxeSerializer, PaiementSerializer, RapportSerializer
from django.db.models import Sum
from datetime import datetime, timedelta

# Create your views here.

class PlaceViewSet(viewsets.ModelViewSet):
    queryset = Place.objects.all()
    serializer_class = PlaceSerializer

class CommercantViewSet(viewsets.ModelViewSet):
    queryset = Commercant.objects.all()
    serializer_class = CommercantSerializer

class TaxeViewSet(viewsets.ModelViewSet):
    queryset = Taxe.objects.all()
    serializer_class = TaxeSerializer

class PaiementViewSet(viewsets.ModelViewSet):
    queryset = Paiement.objects.all()
    serializer_class = PaiementSerializer

class RapportViewSet(viewsets.ModelViewSet):
    queryset = Rapport.objects.all()
    serializer_class = RapportSerializer

@api_view(['GET'])
def rapports_recettes(request):
    # Calcul des recettes totales
    total_recettes = Paiement.objects.filter(statut='payé').aggregate(total=Sum('montant'))['total'] or 0
    
    # Recettes du jour
    today = datetime.now().date()
    recettes_today = Paiement.objects.filter(statut='payé', date__date=today).aggregate(total=Sum('montant'))['total'] or 0
    
    # Recettes du mois
    month_start = today.replace(day=1)
    recettes_month = Paiement.objects.filter(statut='payé', date__date__gte=month_start).aggregate(total=Sum('montant'))['total'] or 0
    
    data = {
        "total_recettes": total_recettes,
        "recettes_today": recettes_today,
        "recettes_month": recettes_month,
    }
    return Response(data)
