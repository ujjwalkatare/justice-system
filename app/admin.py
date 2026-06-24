from django.contrib import admin
from .models import Citizen, Lawyer, Police, Case, StegoExpert

# Register your models here.
admin.site.register(Citizen)
admin.site.register(Lawyer)
admin.site.register(Police)
admin.site.register(Case)
admin.site.register(StegoExpert)