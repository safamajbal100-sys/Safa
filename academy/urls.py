from django.urls import path
from . import views

urlpatterns = [
    path("", views.subjects_list, name="subjects_list"),
    path("subject/<int:subject_id>/", views.subject_detail, name="subject_detail"),

    # الجديد:
    path("teacher/<int:teacher_id>/chapters/", views.chapters_list, name="chapters_list"),
    path("teacher/<int:teacher_id>/chapters/", views.chapters_list, name="chapters_list"),
    path("chapter/<int:chapter_id>/lessons/", views.lessons_list, name="lessons_list"),
]

from django.urls import path
from . import views

urlpatterns = [
    # ... روابطك القديمة

    path("lesson/<int:lesson_id>/", views.lesson_detail, name="lesson_detail"),
    path("lesson/<int:lesson_id>/watched/", views.toggle_watched, name="toggle_watched"),
]

from django.urls import path
from . import views

urlpatterns = [

    # صفحة المواد الدراسية
    path("", views.subjects_list, name="subjects_list"),

    # صفحة مادة وحدة → الأساتذة
    path("subject/<int:subject_id>/", views.subject_detail, name="subject_detail"),

    # فصول الأستاذ
    path("teacher/<int:teacher_id>/chapters/", views.chapters_list, name="chapters_list"),

    # محاضرات الفصل
    path("chapter/<int:chapter_id>/lessons/", views.lessons_list, name="lessons_list"),

    # مشاهدة محاضرة
    path("lesson/<int:lesson_id>/", views.lesson_detail, name="lesson_detail"),

    # تم تعليم المحاضرة كمشاهدة
    path("lesson/<int:lesson_id>/watched/", views.toggle_watched, name="toggle_watched"),
]