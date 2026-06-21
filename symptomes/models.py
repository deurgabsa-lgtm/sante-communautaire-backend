from django.db import models


class Symptome(models.Model):
    nom         = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    categorie   = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

    class Meta:
        db_table = 'symptome'


class Maladie(models.Model):
    nom         = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.nom

    class Meta:
        db_table = 'maladie'


class SymptomeMaladie(models.Model):
    symptome = models.ForeignKey(Symptome, on_delete=models.CASCADE)
    maladie  = models.ForeignKey(Maladie, on_delete=models.CASCADE)
    poids    = models.IntegerField(default=1)

    class Meta:
        db_table = 'symptome_maladie'


class Consultation(models.Model):
    patient    = models.ForeignKey('patients.Patient', on_delete=models.CASCADE)
    date       = models.DateTimeField(auto_now_add=True)
    symptomes  = models.ManyToManyField(Symptome, through='ConsultationSymptome', blank=True)
    diagnostic = models.CharField(max_length=200, blank=True)
    notes      = models.TextField(blank=True)

    def __str__(self):
        return f"Consultation {self.patient} - {self.date}"

    class Meta:
        db_table = 'consultation'
        ordering = ['-date']


class ConsultationSymptome(models.Model):
    consultation = models.ForeignKey(Consultation, on_delete=models.CASCADE)
    symptome     = models.ForeignKey(Symptome, on_delete=models.CASCADE)

    class Meta:
        db_table = 'consultation_symptome'


class Recommandation(models.Model):
    URGENCE_CHOICES = [
        ('Faible',  'Faible'),
        ('Moyenne', 'Moyenne'),
        ('Haute',   'Haute'),
        ('Urgence', 'Urgence'),
    ]
    maladie           = models.ForeignKey(Maladie, on_delete=models.CASCADE)
    traitement        = models.TextField()
    urgence           = models.CharField(max_length=50, choices=URGENCE_CHOICES)
    reference_hopital = models.BooleanField(default=False)

    class Meta:
        db_table = 'recommandation'
