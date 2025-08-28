from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .models import User, Question, Result, Career, University, MentorQuestion
from .serializers import (
    RegisterSerializer, UserSerializer, QuestionSerializer, ResultSerializer,
    CareerSerializer, UniversitySerializer, MentorQuestionSerializer
)

# Ro'yxatdan o'tish
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

# Login qilish (token berish)
class LoginView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        else:
            return Response({"error": "Login yoki parol noto‘g‘ri"}, status=status.HTTP_401_UNAUTHORIZED)

# Profil ma’lumotlarini olish
class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        return self.request.user

# Test savollari ro‘yxati
class QuestionListView(generics.ListAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = (permissions.AllowAny,)

# Test natijasini yaratish (saqlash)
class ResultCreateView(generics.CreateAPIView):
    serializer_class = ResultSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# Foydalanuvchining barcha natijalari
class ResultListView(generics.ListAPIView):
    serializer_class = ResultSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Result.objects.filter(user=self.request.user)

# Kasblar ro‘yxati
class CareerListView(generics.ListAPIView):
    queryset = Career.objects.all()
    serializer_class = CareerSerializer
    permission_classes = (permissions.AllowAny,)

# Universitetlar ro‘yxati
class UniversityListView(generics.ListAPIView):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    permission_classes = (permissions.AllowAny,)

# Mentor savollari yaratish (foydalanuvchi uchun)
class MentorQuestionCreateView(generics.CreateAPIView):
    serializer_class = MentorQuestionSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# Mentor savollarini faqat admin ko‘rishi mumkin
class MentorQuestionListView(generics.ListAPIView):
    serializer_class = MentorQuestionSerializer
    permission_classes = (permissions.IsAdminUser,)

    def get_queryset(self):
        return MentorQuestion.objects.all()
