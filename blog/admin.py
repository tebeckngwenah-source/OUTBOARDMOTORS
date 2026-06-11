# blog/admin.py

from django.contrib import admin
from django.utils.html import format_html
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = [
        'image_preview',
        'title',
        'category_badge',
        'is_published',
        'is_featured',
        'read_time_minutes',
        'created_at',
    ]
    list_filter     = ['category', 'is_published', 'is_featured']
    list_editable   = ['is_published', 'is_featured']
    search_fields   = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    list_per_page   = 20
    date_hierarchy  = 'created_at'
    save_on_top     = True
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Post Details', {
            'fields': ('title', 'slug', 'category', 'read_time_minutes')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'featured_image')
        }),
        ('Publishing', {
            'fields': ('is_published', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def image_preview(self, obj):
        if obj.featured_image:
            return format_html(
                '<img src="{}" style="height:45px; width:65px; object-fit:cover; border-radius:6px;" />',
                obj.featured_image.url
            )
        return format_html('<span style="color:#94a3b8; font-size:0.78rem;">No image</span>')
    image_preview.short_description = 'Image'

    def category_badge(self, obj):
        colors = {
            'buying_guide': ('#1d4ed8', '#eff6ff'),
            'maintenance':  ('#059669', '#f0fdf4'),
            'technical':    ('#7c3aed', '#f5f3ff'),
            'news':         ('#d97706', '#fffbeb'),
            'tips':         ('#0891b2', '#ecfeff'),
        }
        color, bg = colors.get(obj.category, ('#475569', '#f8fafc'))
        return format_html(
            '<span style="background:{}; color:{}; padding:3px 8px; border-radius:10px; font-size:0.72rem; font-weight:700;">{}</span>',
            bg, color, obj.get_category_display()
        )
    category_badge.short_description = 'Category'