from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .demo import DEMO_PASSWORD, DEMO_USER
from .forms import CommentForm
from .models import Post


def home(request):
    posts = Post.objects.filter(published=True)
    return render(request, "blog/home.html", {"posts": posts, "user_name": DEMO_USER, "password": DEMO_PASSWORD})


def post(request, pk):
    item = get_object_or_404(Post, pk=pk, published=True)
    form = CommentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        comment = form.save(commit=False)
        comment.post = item
        comment.save()
        messages.success(request, "Comment added.")
        return redirect(item)
    return render(request, "blog/post.html", {"post": item, "form": form})
