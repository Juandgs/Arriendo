from django.db import models

# Create your models here.

class propietario(models.Model):
    nombre = models.CharField(max_length=100)
    contrseña = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nombre
    
class arrendatario(models.Model):
    nombre = models.CharField(max_length=100)
    contrseña = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nombre
    
class tipoPropiedad(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
    
class estado(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
    

    
class propiedad(models.Model):
    direccion = models.CharField(max_length=200)
    cuidad = models.CharField(max_length=100)
    metros_cuadrados = models.DecimalField(max_digits=10, decimal_places=2)
    num_habitaciones = models.IntegerField()
    num_banos = models.IntegerField()
    monto_arriendo = models.DecimalField(max_digits=10, decimal_places=2)
    tipoPropiedad = models.ForeignKey(tipoPropiedad, on_delete=models.CASCADE)
    propietario = models.ForeignKey(propietario, on_delete=models.CASCADE)
    estado = models.ForeignKey(estado, on_delete=models.CASCADE)

    def __str__(self):
        return self.direccion
    
class contrato(models.Model):
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    propietario = models.ForeignKey(propietario, on_delete=models.CASCADE)
    arrendatario = models.ForeignKey(arrendatario, on_delete=models.CASCADE)
    propiedad = models.ForeignKey(propiedad, on_delete=models.CASCADE)
    estado = models.ForeignKey(estado, on_delete=models.CASCADE)

    def __str__(self):
        return f"Contrato {self.id} - {self.prpietario.nombre} y {self.arrendatario.nombre}"