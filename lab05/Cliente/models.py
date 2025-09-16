from django.db import models

class Cliente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    dni = models.CharField(max_length=8, unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    email = models.EmailField(unique=True)
    fecha_nacimiento = models.DateField()
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"



class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.PositiveIntegerField(default=0)
    estado = models.CharField( max_length=20,
            choices=[('disponible', 'Disponible'),
                    ('agotado', 'Agotado'),
                    ('descontinuado', 'Descontinuado')],
                default='disponible'
                )
    fecha_ingreso = models.DateTimeField(auto_now_add=True)  
    fecha_salida = models.DateTimeField(auto_now=True)      

    def __str__(self):
        return f"{self.nombre} - {self.marca} (${self.precio})"

