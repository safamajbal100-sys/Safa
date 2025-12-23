from django.shortcuts import render, get_object_or_404
from .models import Subject, Teacher
from django.shortcuts import render, get_object_or_404
from .models import Lesson

def subjects_list(request):
    subjects = Subject.objects.all()
    return render(request, "academy/subjects_list.html", {
        "subjects": subjects
    })

def subject_detail(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    teachers = Teacher.objects.filter(subject=subject)
    return render(request, "academy/subject_detail.html", {
        "subject": subject,
        "teachers": teachers
    })

from .models import Teacher, Chapter

def chapters_list(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    chapters = Chapter.objects.filter(teacher=teacher)
    return render(request, "academy/chapters_list.html", {
        "teacher": teacher,
        "chapters": chapters
    })

from .models import Chapter, Lesson

def lessons_list(request, chapter_id):
    chapter = get_object_or_404(Chapter, id=chapter_id)
    lessons = Lesson.objects.filter(chapter=chapter)
    return render(request, "academy/lessons_list.html", {
        "chapter": chapter,
        "lessons": lessons
    })

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Subject, Teacher, Chapter, Lesson, LessonProgress

@login_required
def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)

    progress, _ = LessonProgress.objects.get_or_create(
        user=request.user, lesson=lesson
    )

    return render(request, "academy/lesson_detail.html", {
        "lesson": lesson,
        "watched": progress.watched
    })

@login_required
def toggle_watched(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    progress, _ = LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)

    # إذا checkbox موجود = watched True، إذا مو موجود = False
    progress.watched = ("watched" in request.POST)
    progress.save()

    return redirect("lesson_detail", lesson_id=lesson.id)

def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    return render(request, "academy/lesson_detail.html", {
        "lesson": lesson
    })

from django.shortcuts import render, get_object_or_404
from .models import Lesson

def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)

    video_url = lesson.video_url
    embed_url = ""

    if "youtu.be/" in video_url:
        video_id = video_url.split("youtu.be/")[1].split("?")[0]
        embed_url = f"https://www.youtube.com/embed/{video_id}"
    elif "youtube.com/watch" in video_url:
        video_id = video_url.split("v=")[1].split("&")[0]
        embed_url = f"https://www.youtube.com/embed/{video_id}"
    else:
        embed_url = video_url  # اذا رابط مو يوتيوب

    return render(request, "academy/lesson_detail.html", {
        "lesson": lesson,
        "embed_url": embed_url
    })