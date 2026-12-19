from django.shortcuts import get_object_or_404, redirect, render

from .models import Category, Post


def post_list(request, category_slug=None):
    posts = Post.objects.filter(published=True).select_related("category")
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        posts = posts.filter(category=category)
    context = {"posts": posts, "category": category, "categories": Category.objects.all()}
    return render(request, "blog/list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, published=True)
    if request.method == "POST":
        author = request.POST.get("author", "").strip()
        text = request.POST.get("text", "").strip()
        if author and text:
            post.comments.create(author=author, text=text)
        return redirect("blog:detail", slug=post.slug)
    return render(request, "blog/detail.html", {"post": post})
