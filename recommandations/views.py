from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class RecommandationView(APIView):
    def post(self, request):
        symptomes = request.data.get("symptomes", [])

        recommandations = []
        if "fièvre" in symptomes:
            recommandations.append("Prendre du paracétamol et consulter un médecin.")
        if "toux" in symptomes:
            recommandations.append("Boire beaucoup d’eau et consulter si persistant.")

        return Response(
            {"recommandations": recommandations},
            status=status.HTTP_200_OK
        )
