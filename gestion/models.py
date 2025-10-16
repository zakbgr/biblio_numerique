from django.db import models

# Create your models here.

class Auteur(models.Model) :
    nom  = models.CharField(max_length=20)
    prenom = models.CharField(max_length=20)
    nationalite = models.CharField(max_length=20)
    date_naissance = models.DateField()
    ## __def__
        


class Livre(models.Model):
    titre  = models.CharField(max_length=20)
    isbn  = models.CharField(max_length=20,unique=True)
    date_publication  = models.DateField()
    nombre_pages  = models.IntegerField()
    auteur  = models.ForeignKey(
        Auteur , on_delete=models.CASCADE 
    )
    disponible = models.BooleanField() 

class Emprunt (models.Model):
    nom_lecteur = models.CharField(max_length=20 )
    livre = models.ForeignKey(
        Livre , on_delete=models.CASCADE
    )
    date_emprunt = models.DateField() 
    date_retour = models.DateField() 



