from django.contrib import admin
from .models import (Client,Chauffeur,Vehicule ,Destination ,Type_service ,Tarification,Tournee , Expedition ,Facture , Tracking,Incident)
# Register your models here.
admin.site.register(Client)
admin.site.register(Chauffeur)
admin.site.register(Vehicule)
admin.site.register(Destination)
admin.site.register(Type_service)
admin.site.register(Tarification)
admin.site.register(Tournee)
admin.site.register(Expedition)
admin.site.register(Facture)
admin.site.register(Tracking)
admin.site.register(Incident)

