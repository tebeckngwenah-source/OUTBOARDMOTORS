# motors/models.py

from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Brand(models.Model):
    """Motor brands like Yamaha, Honda, Mercury etc."""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    logo = models.ImageField(upload_to='brands/', blank=True, null=True)
    is_official_dealer = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Brand'
        verbose_name_plural = 'Brands'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Motor(models.Model):
    """Main motor/engine product model"""

    # Condition choices
    CONDITION_NEW = 'new'
    CONDITION_USED = 'used'
    CONDITION_CHOICES = [
        (CONDITION_NEW, 'New'),
        (CONDITION_USED, 'Used'),
    ]

    # Shaft length choices
    SHAFT_SHORT = 'short'
    SHAFT_LONG = 'long'
    SHAFT_EXTRA_LONG = 'extra_long'
    SHAFT_CHOICES = [
        (SHAFT_SHORT, 'Short (15" / 38cm)'),
        (SHAFT_LONG, 'Long (20" / 51cm)'),
        (SHAFT_EXTRA_LONG, 'Extra Long (25" / 63cm)'),
    ]

    # Steering choices
    STEERING_TILLER = 'tiller'
    STEERING_REMOTE = 'remote'
    STEERING_CHOICES = [
        (STEERING_TILLER, 'Tiller Handle'),
        (STEERING_REMOTE, 'Remote Control'),
    ]

    # Starting system choices
    START_MANUAL = 'manual'
    START_ELECTRIC = 'electric'
    START_BOTH = 'both'
    START_CHOICES = [
        (START_MANUAL, 'Manual Start'),
        (START_ELECTRIC, 'Electric Start'),
        (START_BOTH, 'Manual & Electric Start'),
    ]

    # Fuel type choices
    FUEL_PETROL = 'petrol'
    FUEL_DIESEL = 'diesel'
    FUEL_ELECTRIC = 'electric'
    FUEL_CHOICES = [
        (FUEL_PETROL, 'Petrol'),
        (FUEL_DIESEL, 'Diesel'),
        (FUEL_ELECTRIC, 'Electric'),
    ]

    # Cylinders
    CYLINDER_CHOICES = [
        (1, '1 Cylinder'),
        (2, '2 Cylinders'),
        (3, '3 Cylinders'),
        (4, '4 Cylinders'),
        (6, '6 Cylinders'),
        (8, '8 Cylinders'),
    ]

    # Basic Info
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='motors')
    model_name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, max_length=250)
    year = models.PositiveIntegerField(null=True, blank=True, help_text='Year of manufacture (mainly for used motors)')
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default=CONDITION_NEW)

    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True,
        help_text='Original price before discount (leave blank if no discount)'
    )
    is_featured = models.BooleanField(default=False, help_text='Show on homepage')
    is_available = models.BooleanField(default=True)

    # Technical Specs
    horsepower = models.PositiveIntegerField(verbose_name='Horsepower (HP)')
    shaft_length = models.CharField(max_length=20, choices=SHAFT_CHOICES)
    steering = models.CharField(max_length=20, choices=STEERING_CHOICES)
    starting_system = models.CharField(max_length=20, choices=START_CHOICES)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default=FUEL_PETROL)
    cylinders = models.PositiveIntegerField(choices=CYLINDER_CHOICES, null=True, blank=True)
    weight_kg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name='Weight (kg)')
    displacement_cc = models.PositiveIntegerField(null=True, blank=True, verbose_name='Displacement (cc)')

    # Features
    has_power_trim = models.BooleanField(default=False, verbose_name='Power Trim & Tilt')
    is_high_thrust = models.BooleanField(default=False, verbose_name='High Thrust')
    has_alternator = models.BooleanField(default=False, verbose_name='Alternator/Charging')

    # Description & SEO
    short_description = models.TextField(
        max_length=500,
        blank=True,
        help_text='Short description shown in product cards'
    )
    description = models.TextField(blank=True, help_text='Full product description')
    key_features = models.TextField(
        blank=True,
        help_text='Enter each feature on a new line. These will show as bullet points.'
    )

    # Stock
    stock_number = models.CharField(max_length=50, blank=True, help_text='Internal stock number')
    hours_used = models.PositiveIntegerField(
        null=True, blank=True,
        help_text='Hours of use (for used motors only)'
    )

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = 'Motor'
        verbose_name_plural = 'Motors'

    def __str__(self):
        return f"{self.brand.name} {self.model_name} {self.horsepower}HP"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.brand.name}-{self.model_name}-{self.horsepower}hp")
            slug = base_slug
            counter = 1
            while Motor.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('motors:motor_detail', kwargs={'slug': self.slug})

    @property
    def is_on_sale(self):
        return self.original_price is not None and self.original_price > self.price

    @property
    def discount_percentage(self):
        if self.is_on_sale:
            discount = ((self.original_price - self.price) / self.original_price) * 100
            return round(discount)
        return 0

    @property
    def warranty(self):
        if self.condition == self.CONDITION_NEW:
            if self.brand.name.lower() == 'suzuki':
                return '10 Years Warranty'
            return '6 Years Warranty'
        return '12 Months Warranty'

    @property
    def shaft_display(self):
        shaft_map = {
            'short': '15" Short',
            'long': '20" Long',
            'extra_long': '25" Extra Long',
        }
        return shaft_map.get(self.shaft_length, self.shaft_length)

    @property
    def main_image(self):
        first_image = self.images.filter(is_primary=True).first()
        if not first_image:
            first_image = self.images.first()
        return first_image

    @property
    def key_features_list(self):
        if self.key_features:
            return [f.strip() for f in self.key_features.split('\n') if f.strip()]
        return []


class MotorImage(models.Model):
    """Multiple images per motor - uploaded via admin"""
    motor = models.ForeignKey(Motor, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/%Y/%m/')
    alt_text = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-is_primary', 'order']
        verbose_name = 'Motor Image'
        verbose_name_plural = 'Motor Images'

    def __str__(self):
        return f"Image for {self.motor}"

    def save(self, *args, **kwargs):
        # If this is set as primary, unset all others for this motor
        if self.is_primary:
            MotorImage.objects.filter(motor=self.motor, is_primary=True).update(is_primary=False)
        super().save(*args, **kwargs)