from django.contrib import admin
from .models import Service, ServiceDescription

class ServiceDescriptionInline(admin.TabularInline):
    model = ServiceDescription
    extra = 1


# Register your models here.
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    inlines = [ServiceDescriptionInline]
    list_display = ('title', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    prepopulated_fields = {'slug': ('title',)}





