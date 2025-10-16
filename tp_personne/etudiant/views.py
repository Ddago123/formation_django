from django.shortcuts import render, redirect, get_object_or_404
from .models import Etudiant

#fonction pour afficher la liste des etudiants
def liste_etudiants(request):
    etudiants = Etudiant.objects.all()
    return render(request, 'etudiant/liste_etudiant.html', {'etudiants': etudiants})

#fonction pour enregistrer un etudiant
def enregistrer_etudiant(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        age = request.POST.get('age')
        nci = request.POST.get('nci')
        Etudiant.objects.create(nom=nom, prenom=prenom, age=age, nci=nci)
        return redirect('liste_etudiant')
    return render(request, 'etudiant/formulaire_etudiant.html')

#fonction pour modifier un etudiant
def modifier_etudiant(request, etudiant_id):
    etudiant = get_object_or_404(Etudiant, id=etudiant_id)
    
    if request.method == 'POST':
        etudiant.nom = request.POST.get('nom')
        etudiant.prenom = request.POST.get('prenom')
        etudiant.age = request.POST.get('age')
        etudiant.nci = request.POST.get('nci')
        etudiant.save()
        return redirect('liste_etudiant') 
    return render(request, 'etudiant/formulaire_etudiant.html', {'etudiant': etudiant}) #

#fonction pour supprimer un etudiant
def supprimer_etudiant(request, etudiant_id):
    etudiant = get_object_or_404(Etudiant, id=etudiant_id)
    if request.method == 'POST':
        etudiant.delete()
        return redirect('liste_etudiant')
    return render(request, 'etudiant/confirmation_suprimer_etudiant.html', {'etudiant': etudiant})