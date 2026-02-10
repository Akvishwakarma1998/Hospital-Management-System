from django.contrib import admin
from .models import Appoint
from .models import Doctor,Ambulance


class mainadmin(admin.ModelAdmin):
    list_display=('id','Name','Spacialzation','Mobile','Day','Time')
admin.site.register(Doctor,mainadmin)

class appoi(admin.ModelAdmin):
   list_display=('id','Name','Mobile','Male','Address','Age','Department','Date')
admin.site.register(Appoint,appoi)

class Ambu(admin.ModelAdmin):
    list_display=('id','Name','Mobile','Address','Ambulance')
admin.site.register(Ambulance,Ambu)
