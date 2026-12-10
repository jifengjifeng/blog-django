from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def index(request):
    """首页：作者介绍 + 按日期倒序排列的全部文章。游客也能看。"""
    posts = BlogPost.objects.select_related("owner")
    return render(
        request,
        "blogs/index.html",
        {"posts": posts, "post_count": posts.count()},
    )


def post_detail(request, post_id):
    """文章详情页：显示全文。游客也能看。"""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=post_id)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def new_post(request):
    """发表新文章：必须是登录用户，owner 直接取当前用户。"""
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user  # 关键：作者由服务端决定，不能从表单伪造
            post.save()
            return redirect(post)
    else:
        form = BlogPostForm()
    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "page_title": "写一篇新文章", "submit_label": "发布"},
    )


@login_required
def edit_post(request, post_id):
    """编辑文章：登录 + 必须是作者本人，否则 403。"""
    post = get_object_or_404(BlogPost, pk=post_id)

    if post.owner_id != request.user.id:
        return render(
            request,
            "blogs/forbidden.html",
            {"post": post},
            status=403,
        )

    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect(post)
    else:
        form = BlogPostForm(instance=post)
    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "page_title": "编辑文章", "submit_label": "保存修改", "post": post},
    )
