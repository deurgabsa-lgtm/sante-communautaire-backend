from django.contrib import admin
from .models import Symptome, Maladie, Consultation, Recommandation, SymptomeMaladie

@admin.register(Symptome)
class SymptomeAdmin(admin.ModelAdmin):
    list_display = ['nom', 'categorie']
    search_fields = ['nom', 'categorie']

@admin.register(Maladie)
class MaladieAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']

@admin.register(Recommandation)
class RecommandationAdmin(admin.ModelAdmin):
    list_display = ['maladie', 'urgence', 'reference_hopital']

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ['patient', 'date', 'diagnostic']

@admin.register(SymptomeMaladie)
class SymptomeMaladieAdmin(admin.ModelAdmin):
    list_display = ['symptome', 'maladie', 'poids']