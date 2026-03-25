from django.contrib import admin
from .models import Barber, BarberGallery, Service, Appointment, SiteSettings, ContactMessage


# Inline gallery images inside each Barber
class BarberGalleryInline(admin.TabularInline):
    model = BarberGallery
    extra = 1

class BarberAdmin(admin.ModelAdmin):
    inlines = [BarberGalleryInline]

# Register models
admin.site.register(Barber, BarberAdmin)
admin.site.register(Service)
admin.site.register(Appointment)
admin.site.register(ContactMessage)

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()