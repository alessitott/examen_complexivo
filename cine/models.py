from django.db import models

class Shows(models.Model):
    movie_title = models.CharField(max_length=120) 
    room = models.CharField(max_length=20)  
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,  
        default=0)
    available_seats = models.IntegerField() 
    def __str__(self):
        return f"{self.movie_title}({self.available_seats})"

class Reservation(models.Model):
    #marca = models.ForeignKey(Marca, on_delete=models.PROTECT, related_name="vehiculos")
    #modelo = models.CharField(max_length=120)
    #anio = models.IntegerField()
    #placa = models.CharField(max_length=20, unique=True)
    #color = models.CharField(max_length=60, blank=True, default="")
    #creado_en = models.DateTimeField(auto_now_add=True)
    
    show_id = models.ForeignKey(Shows,on_delete=models.PROTECT, related_name="reservations" )
    customer_name = models.CharField(max_length=120)
    seats= models.IntegerField() 
    class Status(models.TextChoices):
        RESERVED = "reservado", "Reservado"
        CONFIRMED = "confirmado", "Confirmado"
        CANCELLED = "cancelado", "Cancelado"

    estado = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RESERVED
    )
    status= models.CharField(max_length=20 )
    created_at= models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.show_id.id} ({self.customer_name})"