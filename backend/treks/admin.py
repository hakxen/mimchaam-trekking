from django.contrib import admin
from .models import Trek

# Register your models here.

@admin.register(Trek)
class TrekAdmin(admin.ModelAdmin):
    list_display = ('title', 'difficulty', 'duration', 'price')
    search_fields = ('title', 'description')
    list_filter = ('difficulty',)
