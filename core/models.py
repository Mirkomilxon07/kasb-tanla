from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom User modeli
class User(AbstractUser):
    GENDER_CHOICES = (
        ('M', 'Erkak'),
        ('F', 'Ayol'),
        ('O', 'Boshqa'),
    )
    yosh = models.PositiveIntegerField(null=True, blank=True)
    jins = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username


# Test savollari modeli
class Question(models.Model):
    DIRECTION_CHOICES = (
        ('math', 'Matematika'),
        ('logic', 'Mantiq'),
        ('creative', 'Ijod'),
        ('communication', 'Muloqot'),
        ('leadership', 'Liderlik'),
    )
    text = models.TextField()
    direction = models.CharField(max_length=20, choices=DIRECTION_CHOICES)

    def __str__(self):
        return f"{self.direction} - {self.text[:50]}"


# Javoblar modeli
class Answer(models.Model):
    question = models.ForeignKey(Question, related_name='answers', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    score_math = models.IntegerField(default=0)
    score_logic = models.IntegerField(default=0)
    score_creativity = models.IntegerField(default=0)
    score_communication = models.IntegerField(default=0)
    score_leadership = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.question.text[:20]} - {self.text}"


# Test natijalari modeli
class Result(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='results')
    math_score = models.IntegerField(default=0)
    logic_score = models.IntegerField(default=0)
    creative_score = models.IntegerField(default=0)
    communication_score = models.IntegerField(default=0)
    leadership_score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Natija: {self.user.username} - {self.created_at.strftime('%Y-%m-%d')}"


# Kasb modeli
class Career(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    skills = models.TextField(help_text="Kerakli ko‘nikmalar ro‘yxati")
    average_salary = models.DecimalField(max_digits=10, decimal_places=2)
    study_duration = models.CharField(max_length=50)
    market_demand = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Universitet modeli
class University(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=100)
    offered_majors = models.TextField(help_text="Taklif qilinadigan yo‘nalishlar ro‘yxati")
    website = models.URLField()
    careers = models.ManyToManyField(Career, related_name='universities')

    def __str__(self):
        return self.name


# Mentor savollari modeli
class MentorQuestion(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mentor_questions')
    question_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    answered = models.BooleanField(default=False)

    def __str__(self):
        return f"Savol by {self.user.username} at {self.created_at.strftime('%Y-%m-%d %H:%M')}"
