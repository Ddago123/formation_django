from django.db import models

class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    age = models.IntegerField()
    nci = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}, {self.age} ans, {self.nci}"