from django.contrib import admin

# Register your models here.
from .models import Resume
from .models import Project, Experience
from .models import Contact

admin.site.register(Resume)

admin.site.register(Project)
admin.site.register(Experience)

admin.site.register(Contact)

# name&pasword of admin:
# username: mahesh
# password: mahinani