from rest_framework import serializers
from .models import Shows, Reservation

class ShowsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shows
        fields = ["id", "movie_title", "room", "price", "available_seats"]

class ReservationSerializer(serializers.ModelSerializer):
    show_nombre = serializers.CharField(source="show_id.movie_title", read_only=True)

    class Meta:
        model = Reservation
        fields = ["id", "show_id", "show_nombre", "customer_name", "seats", "status", "created_at"]