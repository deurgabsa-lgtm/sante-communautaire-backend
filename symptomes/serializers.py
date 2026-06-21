from rest_framework import serializers
from .models import Symptome, Maladie, Consultation, Recommandation, ConsultationSymptome


class SymptomeSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Symptome
        fields = '__all__'


class MaladieSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Maladie
        fields = '__all__'


class ConsultationSerializer(serializers.ModelSerializer):
    patient_nom = serializers.SerializerMethodField()
    date_fmt    = serializers.SerializerMethodField()

    class Meta:
        model  = Consultation
        fields = ['id', 'patient', 'patient_nom', 'date', 'date_fmt', 'diagnostic', 'notes']

    def get_patient_nom(self, obj):
        return f"{obj.patient.prenom} {obj.patient.nom}"

    def get_date_fmt(self, obj):
        return obj.date.strftime('%d/%m/%Y %H:%M')


class RecommandationSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Recommandation
        fields = '__all__'
