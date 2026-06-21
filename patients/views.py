from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Patient
from .serializers import PatientSerializer
from groq import Groq
from django.conf import settings
import json

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class DiagnosticIAView(APIView):
    def post(self, request):
        symptomes = request.data.get("symptomes", [])
        if not symptomes:
            return Response({"erreur": "Aucun symptome fourni."}, status=400)
        try:
            client = Groq(api_key=settings.GROQ_API_KEY)
            prompt = f"""Tu es un assistant medical pour agents de sante communautaire au Tchad.
Un patient presente les symptomes suivants : {", ".join(symptomes)}.
Reponds en JSON uniquement avec cette structure exacte :
{{
  "maladies": [{{"nom": "...", "probabilite": "elevee|moyenne|faible", "description": "..."}}],
  "recommandations": ["...", "..."],
  "urgence": "normale|moderee|urgente",
  "conseil": "..."
}}"""
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000
            )
            text = response.choices[0].message.content
            clean = text.replace("```json", "").replace("```", "").strip()
            result = json.loads(clean)
            return Response(result)
        except Exception as e:
            return Response({"erreur": str(e)}, status=500)

class ChatbotIAView(APIView):
    def post(self, request):
        messages = request.data.get("messages", [])
        if not messages:
            return Response({"erreur": "Aucun message fourni."}, status=400)
        try:
            client = Groq(api_key=settings.GROQ_API_KEY)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "system", "content": "Tu es un assistant medical expert pour agents de sante communautaire au Tchad. Reponds en francais, de maniere claire et adaptee aux ressources limitees en zone rurale africaine."}] + messages,
                max_tokens=1000
            )
            return Response({"reponse": response.choices[0].message.content})
        except Exception as e:
            return Response({"erreur": str(e)}, status=500)