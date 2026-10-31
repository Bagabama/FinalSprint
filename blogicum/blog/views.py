"""Представления приложения blog."""

from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.constants import POSTS_ON_MAIN_PAGE
from blog.models import Category, Post


def get_published_posts(posts=None):
    """Возвращает опубликованные посты с подгрузкой связанных объектов."""
    if posts is None:
        posts = Post.objects
    return posts.select_related(
        'author',
        'location',
        'category',
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    """Отображает главную страницу с последними публикациями."""
    post_list = get_published_posts()[:POSTS_ON_MAIN_PAGE]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, post_id):
    """Отображает страницу отдельной публикации."""
    post = get_object_or_404(
        get_published_posts(),
        pk=post_id,
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Отображает страницу с публикациями выбранной категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    post_list = get_published_posts(category.posts)
    context = {
        'category': category,
        'post_list': post_list,
    }
    return render(request, 'blog/category.html', context)
