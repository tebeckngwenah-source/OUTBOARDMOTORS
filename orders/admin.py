# orders/admin.py

from django.contrib import admin
from django.utils.html import format_html
from .models import Order, OrderItem, ContactMessage


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = [
        'motor',
        'quantity',
        'price_at_purchase',
        'order_item_subtotal',
    ]
    can_delete = False

    def order_item_subtotal(self, obj):
        if obj.pk:
            return f'${obj.subtotal:,.2f}'
        return '—'
    order_item_subtotal.short_description = 'Subtotal'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'order_number',
        'first_name',
        'last_name',
        'email',
        'country',
        'order_total',
        'order_payment',
        'status',
        'created_at',
    ]
    list_filter = [
        'status',
        'payment_method',
        'country',
        ('created_at', admin.DateFieldListFilter),
    ]
    search_fields = [
        'order_number',
        'first_name',
        'last_name',
        'email',
        'phone',
    ]
    readonly_fields = ['order_number', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
    list_per_page = 25
    date_hierarchy = 'created_at'
    list_editable = ['status']
    save_on_top = True

    fieldsets = (
        ('Order Information', {
            'fields': (
                'order_number',
                'status',
                'total_amount',
                'payment_method',
                'notes',
            )
        }),
        ('Customer Details', {
            'fields': (
                'first_name',
                'last_name',
                'email',
                'phone',
            )
        }),
        ('Shipping Address', {
            'fields': (
                'address',
                'city',
                'state_province',
                'zip_postal_code',
                'country',
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def order_total(self, obj):
        return f'${obj.total_amount:,.2f}'
    order_total.short_description = 'Total'
    order_total.admin_order_field = 'total_amount'

    def order_payment(self, obj):
        return obj.get_payment_method_display()
    order_payment.short_description = 'Payment Method'

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('items')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'email',
        'phone',
        'subject',
        'motor_interest',
        'is_read',
        'created_at',
    ]
    list_filter = [
        'is_read',
        ('created_at', admin.DateFieldListFilter),
    ]
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    list_per_page = 25
    date_hierarchy = 'created_at'
    save_on_top = True

    fieldsets = (
        ('Message Details', {
            'fields': (
                'name',
                'email',
                'phone',
                'subject',
                'message',
                'motor_interest',
            )
        }),
        ('Status', {
            'fields': ('is_read', 'created_at')
        }),
    )

    actions = ['mark_as_read', 'mark_as_unread']

    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(
            request,
            f'{updated} message(s) marked as read.'
        )
    mark_as_read.short_description = 'Mark selected as read'

    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(
            request,
            f'{updated} message(s) marked as unread.'
        )
    mark_as_unread.short_description = 'Mark selected as unread'