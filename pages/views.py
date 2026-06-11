# pages/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from motors.models import Motor, Brand
from blog.models import BlogPost
from orders.models import ContactMessage


def homepage(request):
    latest_motors = Motor.objects.filter(
        is_available=True
    ).select_related('brand').prefetch_related('images')[:8]

    brands = Brand.objects.all().order_by('order', 'name')

    blog_posts = BlogPost.objects.filter(is_published=True)[:3]

    total_motors = Motor.objects.filter(is_available=True).count()
    new_motors_count = Motor.objects.filter(is_available=True, condition='new').count()
    used_motors_count = Motor.objects.filter(is_available=True, condition='used').count()

    context = {
        'latest_motors': latest_motors,
        'brands': brands,
        'blog_posts': blog_posts,
        'total_motors': total_motors,
        'new_motors_count': new_motors_count,
        'used_motors_count': used_motors_count,
    }
    return render(request, 'pages/home.html', context)


def about(request):
    context = {
        'page_title': 'About Us',
        'why_us': [],  # Empty - uses template defaults above
    }
    return render(request, 'pages/about.html', context)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and subject and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message_text,
            )
            messages.success(
                request,
                "Thank you! Your message has been sent. We will get back to you within 24 hours."
            )
            return redirect('pages:contact')
        else:
            messages.error(request, "Please fill in all required fields.")

    return render(request, 'pages/contact.html', {'page_title': 'Contact Us'})


def faq(request):
    default_faqs = [
        ("What warranty do new outboard motors come with?",
         "All new outboard motors come with a 6-year warranty as standard. Suzuki motors come with an exceptional 10-year warranty. Used motors are covered by a 12-month warranty. All warranties cover manufacturer defects and are fully supported by our service team."),
        ("How long does delivery take?",
         "We deliver across Europe within 2 to 5 working days. Every motor is fully tested, serviced, and prepared for immediate use before it leaves our facility. You receive your motor ready to run — simply mount it and go."),
        ("How do I know which shaft length I need?",
         "Measure your transom height from the top of the transom to the waterline. A short shaft (15 inch / 38cm) suits transoms up to 43cm. A long shaft (20 inch / 51cm) suits transoms up to 56cm. An extra long shaft (25 inch / 63cm) suits transoms from 63cm upward. If unsure, contact our team and we will help you measure correctly."),
        ("What is the difference between tiller handle and remote control steering?",
         "A tiller handle motor is controlled directly by hand from the back of the boat — the handle steers and controls throttle. It is simpler and common on smaller boats. Remote control motors are operated via a steering wheel and throttle lever from the helm, suitable for larger boats with a proper steering console."),
        ("Can I pay on delivery?",
         "Yes. After placing your order online, our team will contact you to confirm your order, discuss shipping costs, and arrange payment. We support bank wire transfer, PayPal, and cash or card on delivery depending on your location. No online payment is required to place your reservation."),
        ("Do you ship outside of Europe?",
         "Yes, we ship worldwide. Shipping costs and delivery times vary by destination. Contact us for a specific shipping quote to your country. We have successfully shipped motors to customers on every continent."),
        ("Can I buy a used motor with confidence?",
         "Absolutely. Every used motor we sell is thoroughly inspected by our certified technicians, compression-tested, serviced, and verified to run correctly. You receive detailed photos, full specifications, and a 12-month warranty. We only sell motors we would be happy to put on our own boat."),
        ("What brands do you stock?",
         "We stock all major outboard motor brands including Yamaha (official dealer), Honda, Mercury, Suzuki, Tohatsu, Evinrude, Mariner, Johnson, and Selva. Our inventory changes frequently — contact us if you are looking for a specific brand or model not currently listed."),
    ]
    return render(request, 'pages/faq.html', {
        'page_title': 'FAQ',
        'faqs': [],
        'default_faqs': default_faqs,
    })
    
def privacy(request):
    """Privacy Policy page"""
    return render(request, 'pages/privacy.html')

def terms(request):
    """Terms and Conditions page"""
    return render(request, 'pages/terms.html')