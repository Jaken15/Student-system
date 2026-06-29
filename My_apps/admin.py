from django.contrib import admin
from .models import Students,Subjects,Enrollment,Question,Choice
# Register your models here.

admin.site.register(Students)
admin.site.register(Subjects)
admin.site.register(Enrollment)
admin.site.register(Question)
admin.site.register(Choice)