from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet, DiagnosticIAView, ChatbotIAView
from symptomes.views import SymptomeViewSet, MaladieViewSet, ConsultationViewSet, RecommandationView

router = DefaultRouter()
router.register(r"patients", PatientViewSet)
router.register(r"symptomes", SymptomeViewSet)
router.register(r"maladies", MaladieViewSet)
router.register(r"consultations", ConsultationViewSet)

def all_routes(request):
    routes = [str(url.pattern) for url in router.urls]
    return JsonResponse({"routes_disponibles": routes})

urlpatterns = [
    path("", all_routes),
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/recommandation/", RecommandationView.as_view()),
    path("api/diagnostic-ia/", DiagnosticIAView.as_view()),
    path("api/chatbot-ia/", ChatbotIAView.as_view()),
]