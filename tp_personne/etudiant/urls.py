from django.urls import path
from etudiant import views as etudiant_views

urlpatterns = [
    path('', etudiant_views.liste_etudiants, name='liste_etudiant'),
    path('enregistrer/', etudiant_views.enregistrer_etudiant, name='enregistrer_etudiants'),
    path('modifier/<int:etudiant_id>/', etudiant_views.modifier_etudiant, name='modifier_etudiant'),
    path('supprimer/<int:etudiant_id>/', etudiant_views.supprimer_etudiant, name='supprimer_etudiant'),   
]