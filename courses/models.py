from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# Преподаватель
class Instructor(models.Model):
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")      
    first_name = models.CharField(max_length=100, verbose_name="Имя")        
    middle_name = models.CharField(max_length=100, blank=True, verbose_name="Отчество")
    
    email = models.EmailField(unique=True)
    specialization = models.CharField(max_length=255)
    rating = models.FloatField(default=5.0)

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}".strip()

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"

# Категория
class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    
    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

# Курс
class Course(models.Model):
    title = models.CharField(max_length=255)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='courses')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='course_images/', blank=True, null=True) # Картинка для красоты

    def __str__(self):
        return self.title

# Запись на курс (связывает пользователя сайта и курс)
class Enrollment(models.Model):
    STATUS_CHOICES = (
        ('PAID', 'Оплачен'),
        ('PENDING', 'Ожидает оплаты'),
    )
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course') # Нельзя записаться на один курс дважды

    def __str__(self):
        return f"{self.student.username} - {self.course.title} ({self.status})"

