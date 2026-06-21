from django.db import models

class Patient(models.Model):
    nom     = models.CharField(max_length=100)
    prenom  = models.CharField(max_length=100)
    age     = models.IntegerField()
    village = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    class Meta:
        db_table = 'patient'
