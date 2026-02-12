from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReservationViewSet, ShowViewSet  

router = DefaultRouter()
router.register(r"shows", ShowViewSet, basename="shows")
router.register(r"reservation", ReservationViewSet, basename="reservation")

urlpatterns = []
urlpatterns += router.urls