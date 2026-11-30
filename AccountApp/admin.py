from django.contrib import admin
from.models import *
from AppointementApp.models import Appointement
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets= UserAdmin.add_fieldsets + (
        ('Informations',
         {'fields' :('email','first_name','last_name')
          }),
    )
#class AppointementStacked(admin.StackedInline):
class AppointementStacked(admin.TabularInline):

    model=Appointement
    extra=1
admin.site.register(Patient)
class DoctorPersoClass(admin.ModelAdmin):
    inlines=[AppointementStacked,]   
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)
admin.site.register(Doctor,DoctorPersoClass)
admin.site.register(Speciality)

