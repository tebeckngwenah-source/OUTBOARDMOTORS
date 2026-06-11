# motors/views.py

from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Min, Max
from .models import Motor, Brand, MotorImage


def motor_list(request):
    """Motors catalog with filters"""
    motors = Motor.objects.filter(
        is_available=True
    ).select_related('brand').prefetch_related('images')

    # --- GET filter parameters ---
    query       = request.GET.get('q', '').strip()
    brand_slug  = request.GET.get('brand', '')
    condition   = request.GET.get('condition', '')
    steering    = request.GET.get('steering', '')
    shaft       = request.GET.get('shaft', '')
    starting    = request.GET.get('starting', '')
    fuel        = request.GET.get('fuel', '')
    power_trim  = request.GET.get('power_trim', '')
    high_thrust = request.GET.get('high_thrust', '')
    hp_min      = request.GET.get('hp_min', '')
    hp_max      = request.GET.get('hp_max', '')
    price_min   = request.GET.get('price_min', '')
    price_max   = request.GET.get('price_max', '')
    sort_by     = request.GET.get('sort', 'featured')

    # --- Apply filters ---
    if query:
        motors = motors.filter(
            Q(brand__name__icontains=query) |
            Q(model_name__icontains=query) |
            Q(description__icontains=query) |
            Q(short_description__icontains=query)
        )

    if brand_slug:
        motors = motors.filter(brand__slug=brand_slug)

    if condition:
        motors = motors.filter(condition=condition)

    if steering:
        motors = motors.filter(steering=steering)

    if shaft:
        motors = motors.filter(shaft_length=shaft)

    if starting:
        motors = motors.filter(starting_system=starting)

    if fuel:
        motors = motors.filter(fuel_type=fuel)

    if power_trim == '1':
        motors = motors.filter(has_power_trim=True)

    if high_thrust == '1':
        motors = motors.filter(is_high_thrust=True)

    if hp_min:
        try:
            motors = motors.filter(horsepower__gte=int(hp_min))
        except ValueError:
            pass

    if hp_max:
        try:
            motors = motors.filter(horsepower__lte=int(hp_max))
        except ValueError:
            pass

    if price_min:
        try:
            motors = motors.filter(price__gte=float(price_min))
        except ValueError:
            pass

    if price_max:
        try:
            motors = motors.filter(price__lte=float(price_max))
        except ValueError:
            pass

    # --- Sorting ---
    sort_options = {
        'featured':   '-is_featured',
        'price_asc':  'price',
        'price_desc': '-price',
        'newest':     '-created_at',
        'hp_asc':     'horsepower',
        'hp_desc':    '-horsepower',
        'name_asc':   'model_name',
    }
    motors = motors.order_by(sort_options.get(sort_by, '-is_featured'), '-created_at')

    # --- Counts for filter badges ---
    total_count = motors.count()

    # --- Price range for slider ---
    price_range = Motor.objects.filter(is_available=True).aggregate(
        min_price=Min('price'),
        max_price=Max('price')
    )
    global_min_price = int(price_range['min_price'] or 0)
    global_max_price = int(price_range['max_price'] or 100000)

    # --- Paginate ---
    paginator = Paginator(motors, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # --- All brands for filter sidebar ---
    all_brands = Brand.objects.all().order_by('name')

    # Build active filters summary
    active_filters = []
    if query:        active_filters.append(('Search', query, 'q'))
    if brand_slug:   active_filters.append(('Brand', brand_slug, 'brand'))
    if condition:    active_filters.append(('Condition', condition.title(), 'condition'))
    if steering:     active_filters.append(('Steering', steering.replace('_', ' ').title(), 'steering'))
    if shaft:        active_filters.append(('Shaft', shaft.replace('_', ' ').title(), 'shaft'))
    if hp_min:       active_filters.append(('Min HP', hp_min, 'hp_min'))
    if hp_max:       active_filters.append(('Max HP', hp_max, 'hp_max'))

    context = {
        'page_obj':          page_obj,
        'motors':            page_obj.object_list,
        'total_count':       total_count,
        'all_brands':        all_brands,
        'sort_by':           sort_by,
        'active_filters':    active_filters,
        'global_min_price':  global_min_price,
        'global_max_price':  global_max_price,
        # Current filter values to keep form state
        'q':           query,
        'brand_slug':  brand_slug,
        'condition':   condition,
        'steering':    steering,
        'shaft':       shaft,
        'starting':    starting,
        'fuel':        fuel,
        'power_trim':  power_trim,
        'high_thrust': high_thrust,
        'hp_min':      hp_min,
        'hp_max':      hp_max,
        'price_min':   price_min,
        'price_max':   price_max,
    }
    return render(request, 'motors/motor_list.html', context)


def motor_detail(request, slug):
    """Single motor detail page"""
    motor = get_object_or_404(
        Motor.objects.select_related('brand').prefetch_related('images'),
        slug=slug,
        is_available=True
    )

    # Increment view count
    Motor.objects.filter(pk=motor.pk).update(views_count=motor.views_count + 1)

    # Related motors: same brand or similar HP
    related_motors = Motor.objects.filter(
        is_available=True
    ).exclude(pk=motor.pk).filter(
        Q(brand=motor.brand) | Q(horsepower__range=(motor.horsepower - 20, motor.horsepower + 20))
    ).select_related('brand').prefetch_related('images')[:4]

    all_images = motor.images.all()

    context = {
        'motor':          motor,
        'all_images':     all_images,
        'related_motors': related_motors,
    }
    return render(request, 'motors/motor_detail.html', context)