from django.contrib import admin
from .models import BotModel
# Register your models here.
@admin.register(BotModel)
class BotAdmin(admin.ModelAdmin):
    list_display=["first_name","last_name","email","city"]