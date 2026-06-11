# blog/views.py

from django.shortcuts import render, get_object_or_404
from .models import BlogPost


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True)
    category = request.GET.get('category', '')
    if category:
        posts = posts.filter(category=category)

    context = {
        'posts': posts,
        'category': category,
        'categories': BlogPost.CATEGORY_CHOICES,
    }
    return render(request, 'blog/blog_list.html', context)


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    related = BlogPost.objects.filter(
        is_published=True,
        category=post.category
    ).exclude(pk=post.pk)[:3]

    context = {'post': post, 'related_posts': related}
    return render(request, 'blog/blog_detail.html', context)