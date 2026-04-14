from django.contrib import admin

# Register your models here.

from main.models import models as models

@admin.register(models.Food)
class FoodAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    list_display_links =("id", "name")
    list_display = ("id", "name", "description", "image", "price", "category","is_active", "added_at")