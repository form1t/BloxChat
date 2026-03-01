from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Profile, Post, Message, ChatMessage


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        avatar = request.POST.get("avatar")  # получаем фото

        if username and password:
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(username=username, password=password)
                Profile.objects.create(user=user, avatar=avatar)  # сохраняем фото
                return redirect("login")

    return render(request, "register.html")

def index_view(request):
    return render(request, "index.html")


def main(request):
    return render(request, "main.html")


def profile_view(request):
    profile = Profile.objects.get(user=request.user)

    if request.method == "POST":
        # редактирование профиля
        new_username = request.POST.get("username")
        new_avatar = request.POST.get("avatar")

        if new_username:
            request.user.username = new_username
            request.user.save()

        if new_avatar is not None:
            profile.avatar = new_avatar
            profile.save()

        return redirect("profile")  # ← ИЗМЕНИ ЗДЕСЬ!

    return render(request, "profile.html", {"profile": profile})





def add_post(request):
    if request.method == "POST":
        title = request.POST.get("title")
        text = request.POST.get("text")
        image_url = request.POST.get("image_url")

        post_add = authenticate(request, title=title, text=text,image_url=image_url, author=request.author)
        redirect('main')
    return render(request, "add_post.html")


def posts_all(request):
    posts = Post.objects.all()
    return render(request, "main.html", {'posts': posts})


def chat(request):
    """
    Чат с id=1 автоматически создаётся, если его ещё нет.
    """
    chat_obj, _ = Message.objects.get_or_create(
        id=1,
        defaults={'name': 'Общий чат'}
    )

    if request.method == 'POST':
        text = request.POST.get('text', '').strip()

        if text and request.user.is_authenticated:
            ChatMessage.objects.create(
                chat=chat_obj,
                sender=request.user,
                text=text
            )
        return redirect('chat')

    # Получаем все сообщения чата, от старых к новым
    messages_list = chat_obj.messages.all().order_by('created_at')
    context = {
        'message': chat_obj,  # Объект чата (для заголовка, аватара и т.д.)
        'messages': messages_list,
    }
    return render(request, 'chat.html', context)






def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")  # <- ИЗМЕНИ ЗДЕСЬ на "index"

    return render(request, "login.html")



def logout_view(request):
    logout(request)
    return redirect("login")

def main_view(request):
    return render(request, "main.html")