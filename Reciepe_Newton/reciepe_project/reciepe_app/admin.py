from django.contrib import admin
from .models import Reciepe

@admin.register(Reciepe)
class ReciepeAdmin(admin.ModelAdmin):
    list_display = ['reciepe_name', 'user', 'reciepe_description']
    search_fields = ['reciepe_name', 'user__username']
