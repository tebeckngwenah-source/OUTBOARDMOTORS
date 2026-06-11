# orders/models.py

from django.db import models
from motors.models import Motor


class Order(models.Model):

    # Payment Method Choices - Professional options only
    PAYMENT_WIRE       = 'wire_transfer'
    PAYMENT_PAYPAL     = 'paypal'
    PAYMENT_DEBIT_CARD = 'debit_card'
    PAYMENT_CREDIT_CARD= 'credit_card'
    PAYMENT_VIRTUAL    = 'virtual_card'
    PAYMENT_CRYPTO     = 'crypto'
    PAYMENT_BANK       = 'bank_deposit'

    PAYMENT_CHOICES = [
        (PAYMENT_DEBIT_CARD,  'Debit Card'),
        (PAYMENT_CREDIT_CARD, 'Credit Card'),
        (PAYMENT_VIRTUAL,     'Virtual Card'),
        (PAYMENT_PAYPAL,      'PayPal'),
        (PAYMENT_WIRE,        'Bank Wire Transfer'),
        (PAYMENT_BANK,        'Bank Deposit'),
        (PAYMENT_CRYPTO,      'Cryptocurrency'),
    ]

    STATUS_PENDING    = 'pending'
    STATUS_CONFIRMED  = 'confirmed'
    STATUS_PROCESSING = 'processing'
    STATUS_SHIPPED    = 'shipped'
    STATUS_DELIVERED  = 'delivered'
    STATUS_CANCELLED  = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_PENDING,    'Pending — Awaiting Confirmation'),
        (STATUS_CONFIRMED,  'Confirmed'),
        (STATUS_PROCESSING, 'Processing'),
        (STATUS_SHIPPED,    'Shipped'),
        (STATUS_DELIVERED,  'Delivered'),
        (STATUS_CANCELLED,  'Cancelled'),
    ]

    # Order reference
    order_number = models.CharField(max_length=20, unique=True, blank=True)

    # Customer Info
    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100)
    email      = models.EmailField()
    phone      = models.CharField(max_length=30)

    # Shipping Address
    address         = models.TextField()
    city            = models.CharField(max_length=100)
    state_province  = models.CharField(max_length=100, blank=True)
    zip_postal_code = models.CharField(max_length=20)
    country         = models.CharField(max_length=100)

    # Payment
    payment_method = models.CharField(max_length=30, choices=PAYMENT_CHOICES)

    # Order Details
    notes        = models.TextField(blank=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status       = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

    def __str__(self):
        return f"Order #{self.order_number} — {self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        if not self.order_number:
            import random
            import string
            self.order_number = 'OME-' + ''.join(
                random.choices(string.ascii_uppercase + string.digits, k=8)
            )
        super().save(*args, **kwargs)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class OrderItem(models.Model):
    order              = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    motor              = models.ForeignKey(Motor, on_delete=models.PROTECT)
    quantity           = models.PositiveIntegerField(default=1)
    price_at_purchase  = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Order Item'
        verbose_name_plural = 'Order Items'

    def __str__(self):
        return f"{self.quantity}x {self.motor} in Order #{self.order.order_number}"

    @property
    def subtotal(self):
        return self.price_at_purchase * self.quantity


class ContactMessage(models.Model):
    name           = models.CharField(max_length=200)
    email          = models.EmailField()
    phone          = models.CharField(max_length=30, blank=True)
    subject        = models.CharField(max_length=200)
    message        = models.TextField()
    motor_interest = models.ForeignKey(
        Motor,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='inquiries'
    )
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f"Message from {self.name} — {self.subject}"