from rest_framework import serializers

class ServiceTypeSerializer(serializers.Serializer):
    movie_title = serializers.CharField()
    genre= serializers.CharField()
    duration_min = serializers.IntegerField()
    rating = serializers.CharField()
    is_active= serializers.BooleanField()
class VehicleServiceSerializer(serializers.Serializer):
    reservation_id = serializers.CharField()
    class Status(serializers.TextChoices):
        CREATEED = "creado", "creado"
        CONFIRMED = "confirmado", "Confirmado"
        CANCELLED = "cancelado", "Cancelado"
        CHECKED_IN = "ingreso", "Ingreso"

    event_type = serializers.ChoiceField(
        choices=Status
    )
    class Source(serializers.TextChoices):
        WEB = "Web", "web"
        MOBILE = "Movil", "movil"
        SYSTEM = "cancelado", "Cancelado"
    source = serializers.ChoiceField(
        choices= Source
        )
    note = serializers.CharField()
    created_at = serializers.DateTimeField()