from django.contrib import admin
from .models import Subject, Teacher, Chapter, Lesson

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Chapter)
admin.site.register(Lesson)