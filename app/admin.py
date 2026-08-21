from django.contrib import admin

from .models import Applicant

@admin.register(Applicant)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'age', 'usmon']
# Register your models here.
