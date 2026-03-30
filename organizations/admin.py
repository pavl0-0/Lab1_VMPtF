from django.contrib import admin
from .models import Organization, Resource, Project

admin.site.register(Organization)
admin.site.register(Resource)
admin.site.register(Project)