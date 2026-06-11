# motors/admin.py

from django.contrib import admin
from django.utils.html import format_html
from .models import Brand, Motor, MotorImage


class MotorImageInline(admin.TabularInline):
    model = MotorImage
    extra = 3
    fields = ['image', 'is_primary', 'alt_text', 'order', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.pk and obj.image:
            return format_html(
                '<img src="{}" style="height:65px; width:90px;'
                ' object-fit:cover; border-radius:6px;" />',
                obj.image.url
            )
        return 'No image yet'
    image_preview.short_description = 'Preview'


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'is_official_dealer',
        'order',
        'brand_motor_count',
    ]
    list_editable = ['is_official_dealer', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_per_page = 30

    def brand_motor_count(self, obj):
        count = obj.motors.filter(is_available=True).count()
        return f'{count} motors in stock'
    brand_motor_count.short_description = 'In Stock'


@admin.register(Motor)
class MotorAdmin(admin.ModelAdmin):
    list_display = [
        'motor_thumbnail',
        'brand',
        'model_name',
        'motor_horsepower',
        'condition',
        'shaft_length',
        'motor_price',
        'motor_on_sale',
        'is_featured',
        'is_available',
        'created_at',
    ]
    list_filter = [
        'brand',
        'condition',
        'shaft_length',
        'steering',
        'starting_system',
        'fuel_type',
        'is_featured',
        'is_available',
        'has_power_trim',
        'is_high_thrust',
    ]
    list_editable = ['is_featured', 'is_available']
    search_fields = ['brand__name', 'model_name', 'stock_number']
    prepopulated_fields = {'slug': ('model_name',)}
    inlines = [MotorImageInline]
    readonly_fields = ['created_at', 'updated_at', 'views_count']
    list_per_page = 20
    date_hierarchy = 'created_at'
    save_on_top = True

    fieldsets = (
        ('Basic Information', {
            'fields': (
                ('brand', 'model_name'),
                'slug',
                ('condition', 'year'),
                'stock_number',
            )
        }),
        ('Pricing', {
            'fields': (
                ('price', 'original_price'),
                ('is_featured', 'is_available'),
            ),
            'description': (
                'Set original_price higher than price '
                'to show a discount badge on the frontend.'
            )
        }),
        ('Technical Specifications', {
            'fields': (
                ('horsepower', 'shaft_length'),
                ('steering', 'starting_system'),
                ('fuel_type', 'cylinders'),
                ('weight_kg', 'displacement_cc'),
                'hours_used',
            )
        }),
        ('Features', {
            'fields': (
                ('has_power_trim', 'is_high_thrust', 'has_alternator'),
            )
        }),
        ('Content and Description', {
            'fields': (
                'short_description',
                'description',
                'key_features',
            ),
            'description': (
                'In Key Features, enter each feature on a separate line. '
                'They will display as bullet points on the product page.'
            )
        }),
        ('Statistics', {
            'fields': ('views_count', 'created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def motor_thumbnail(self, obj):
        img = obj.main_image
        if img and img.image:
            return format_html(
                '<img src="{}" style="height:50px; width:70px;'
                ' object-fit:cover; border-radius:6px;" />',
                img.image.url
            )
        return 'No photo'
    motor_thumbnail.short_description = 'Photo'

    def motor_horsepower(self, obj):
        return f'{obj.horsepower} HP'
    motor_horsepower.short_description = 'HP'
    motor_horsepower.admin_order_field = 'horsepower'

    def motor_price(self, obj):
        if obj.original_price and obj.original_price > obj.price:
            return format_html(
                '<span style="text-decoration:line-through;'
                ' color:#94a3b8; font-size:0.75rem;">${}</span>'
                ' <strong style="color:#ef4444;">${}</strong>',
                obj.original_price,
                obj.price
            )
        return format_html(
            '<strong>${}</strong>',
            obj.price
        )
    motor_price.short_description = 'Price (USD)'
    motor_price.admin_order_field = 'price'

    def motor_on_sale(self, obj):
        if obj.original_price and obj.original_price > obj.price:
            pct = round(
                ((obj.original_price - obj.price) / obj.original_price) * 100
            )
            return f'-{pct}% OFF'
        return '—'
    motor_on_sale.short_description = 'Sale'