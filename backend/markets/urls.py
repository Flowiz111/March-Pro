from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'places', views.PlaceViewSet)
router.register(r'commercants', views.CommercantViewSet)
router.register(r'taxes', views.TaxeViewSet)
router.register(r'paiements', views.PaiementViewSet)
router.register(r'rapports', views.RapportViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('rapports-recettes/', views.rapports_recettes, name='rapports-recettes'),
]