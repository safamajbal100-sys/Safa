from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model

User = get_user_model()

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "كلمتا المرور غير متطابقتين")
            return redirect("accounts:register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "اسم المستخدم موجود")
            return redirect("accounts:register")

        user = User.objects.create_user(username=username, password=password1)
        user.is_approved = False
        user.save()

        messages.success(request, "تم التسجيل ✅ انتظر موافقة الأدمن ثم سجل دخولك")
        return redirect("accounts:login")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is None:
            # احتمال الحساب موجود بس غير موافق عليه
            try:
                u = User.objects.get(username=username)
                if not u.is_approved:
                    messages.error(request, "حسابك بعده مو مُفعل.. انتظر موافقة الأدمن")
                else:
                    messages.error(request, "اسم المستخدم أو كلمة المرور غلط")
            except User.DoesNotExist:
                messages.error(request, "اسم المستخدم أو كلمة المرور غلط")
            return redirect("accounts:login")

        login(request, user)
        return redirect("/subjects/")   # تحويل مباشر لصفحة المواد

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    return redirect("accounts:login")