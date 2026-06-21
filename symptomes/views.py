from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Symptome, Maladie, Consultation
from .serializers import SymptomeSerializer, MaladieSerializer, ConsultationSerializer
from .services import obtenir_recommandation


class SymptomeViewSet(viewsets.ModelViewSet):
    queryset           = Symptome.objects.all()
    serializer_class   = SymptomeSerializer


class MaladieViewSet(viewsets.ModelViewSet):
    queryset           = Maladie.objects.all()
    serializer_class   = MaladieSerializer


class ConsultationViewSet(viewsets.ModelViewSet):
    queryset           = Consultation.objects.all().order_by('-date')
    serializer_class   = ConsultationSerializer


class RecommandationView(APIView):
    def post(self, request):
        symptomes  = request.data.get('symptomes', [])
        patient_id = request.data.get('patient_id')
        notes      = request.data.get('notes', '')

        if not symptomes:
            return Response(
                {'erreur': 'Aucun symptôme fourni'},
                status=status.HTTP_400_BAD_REQUEST
            )

        resultats = obtenir_recommandation(symptomes)

        # Sauvegarder la consultation si un patient est sélectionné
        if patient_id:
            try:
                from patients.models import Patient
                patient    = Patient.objects.get(id=patient_id)
                diagnostic = resultats[0]['maladie'] if resultats else ''
                Consultation.objects.create(
                    patient    = patient,
                    diagnostic = diagnostic,
                    notes      = notes,
                )
            except Exception as e:
                print(f"Erreur sauvegarde consultation : {e}")

        return Response({'recommandations': resultats})
