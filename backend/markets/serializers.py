from rest_framework import serializers
from .models import Place, Commercant, Taxe, Paiement, Rapport
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

class PlaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Place
        fields = '__all__'

class CommercantSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Commercant
        fields = '__all__'

class TaxeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Taxe
        fields = '__all__'

class PaiementSerializer(serializers.ModelSerializer):
    commercant = CommercantSerializer()
    place = PlaceSerializer()

    class Meta:
        model = Paiement
        fields = '__all__'

class RapportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rapport
        fields = '__all__'