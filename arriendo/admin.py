from django.contrib import admin
from .models import propietario, arrendatario, tipoPropiedad, estado, propiedad, contrato

# Register your models here.

admin.site.register(propietario)
admin.site.register(arrendatario)
admin.site.register(tipoPropiedad)
admin.site.register(estado)
admin.site.register(propiedad)
admin.site.register(contrato)