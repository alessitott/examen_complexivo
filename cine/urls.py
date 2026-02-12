from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReservationViewSet, ShowViewSet  
from .movie_catalog_views import service_types_detail, service_types_list_create
from .reservations_events_views import vehicle_services_detail, vehicle_services_list_create
router = DefaultRouter()
router.register(r"shows", ShowViewSet, basename="shows")
router.register(r"reservation", ReservationViewSet, basename="reservation")

urlpatterns = [
    # Mongo
    path("service-types/", service_types_list_create),
    path("service-types//", service_types_detail),
    path("vehicle-services/", vehicle_services_list_create),
    path("vehicle-services//", vehicle_services_detail),
]
urlpatterns += router.urls