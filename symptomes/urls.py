from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SymptomeViewSet, MaladieViewSet, ConsultationViewSet, RecommandationView

router = DefaultRouter()
router.register(r'symptomes', SymptomeViewSet)
router.register(r'maladies', MaladieViewSet)
router.register(r'consultations', ConsultationViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('recommandation/', RecommandationView.as_view()),
]
