# blog/models.py

from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class BlogPost(models.Model):
    """Blog posts / News & Tips"""

    CATEGORY_CHOICES = [
        ('buying_guide', 'Buying Guide'),
        ('maintenance', 'Maintenance Tips'),
        ('technical', 'Technical Info'),
        ('news', 'News'),
        ('tips', 'Tips & Tricks'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, max_length=250)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='tips')
    excerpt = models.TextField(max_length=300, help_text='Short summary shown in blog list')
    content = models.TextField(help_text='Full article content (HTML supported)')
    featured_image = models.ImageField(
        upload_to='blog/%Y/%m/',
        blank=True, null=True
    )
    is_published = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False, help_text='Show on homepage')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    read_time_minutes = models.PositiveIntegerField(default=5)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Blog Post'
        verbose_name_plural = 'Blog Posts'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while BlogPost.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:blog_detail', kwargs={'slug': self.slug})