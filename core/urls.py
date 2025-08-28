# core/urls.py

from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterView, LoginView, ProfileView,
    QuestionListView, ResultCreateView, ResultListView,
    CareerListView, UniversityListView,
    MentorQuestionCreateView, MentorQuestionListView,
)

urlpatterns = [
    # Ro'yxatdan o'tish
    path('auth/register/', RegisterView.as_view(), name='register'),

    # Login qilish (token olish)
    path('auth/login/', LoginView.as_view(), name='login'),

    # Tokenni yangilash
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Profil ma'lumotlari
    path('profile/', ProfileView.as_view(), name='profile'),

    # Test savollari
    path('questions/', QuestionListView.as_view(), name='questions'),

    # Natijalar yaratish va ko'rish
    path('results/', ResultListView.as_view(), name='results_list'),  # GET: natijalar ro'yxati
    path('results/create/', ResultCreateView.as_view(), name='result_create'),  # POST: natija yaratish

    # Kasblar va universitetlar
    path('careers/', CareerListView.as_view(), name='careers'),
    path('universities/', UniversityListView.as_view(), name='universities'),

    # Mentor savollari
    path('mentor/questions/create/', MentorQuestionCreateView.as_view(), name='mentor_question_create'),
    path('mentor/questions/', MentorQuestionListView.as_view(), name='mentor_question_list'),
]
