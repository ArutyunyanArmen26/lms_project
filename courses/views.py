from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.conf import settings
from django.urls import reverse
from .models import Course, Enrollment
import uuid

from yookassa import Configuration, Payment

Configuration.account_id = settings.YOOKASSA_SHOP_ID
Configuration.secret_key = settings.YOOKASSA_SECRET_KEY

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(student=request.user, course=course, status='PAID').exists()
    return render(request, 'courses/course_detail.html', {'course': course, 'is_enrolled': is_enrolled})

@login_required
def process_payment(request, pk):
    course = get_object_or_404(Course, pk=pk)
    
    enrollment, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    if not created and enrollment.status == 'PAID':
        messages.info(request, "Вы уже приобрели этот курс.")
        return redirect('my_courses')

    idempotence_key = str(uuid.uuid4())
    
    payment = Payment.create({
        "amount": {
            "value": str(course.price),
            "currency": "RUB"
        },
        "confirmation": {
            "type": "redirect",
            "return_url": request.build_absolute_uri(reverse('payment_success', args=[course.pk]))
        },
        "capture": True,
        "description": f"Оплата курса: {course.title}"
    }, idempotence_key)

    return redirect(payment.confirmation.confirmation_url)

@login_required
def payment_success(request, pk):
    course = get_object_or_404(Course, pk=pk)
    
    enrollment, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    enrollment.status = 'PAID'
    enrollment.save()
    
    messages.success(request, f"Оплата курса '{course.title}' прошла успешно! (Тестовый режим ЮKassa)")
    return redirect('my_courses')

@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(student=request.user, status='PAID')
    return render(request, 'courses/my_courses.html', {'enrollments': enrollments})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Аккаунт успешно создан! Теперь вы можете войти.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})