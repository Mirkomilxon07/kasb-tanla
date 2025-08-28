from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User, Question, Answer

class AuthTests(APITestCase):
    def setUp(self):
        self.register_url = reverse('register')
        self.login_url = reverse('login')
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'Testpass123!',
            'password2': 'Testpass123!',
            'yosh': 25,
            'jins': 'M'
        }

    def test_user_registration(self):
        response = self.client.post(self.register_url, self.user_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().username, 'testuser')

    def test_user_login(self):
        self.client.post(self.register_url, self.user_data, format='json')
        login_data = {
            'username': 'testuser',
            'password': 'Testpass123!'
        }
        response = self.client.post(self.login_url, login_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

class QuestionTests(APITestCase):
    def setUp(self):
        self.question_url = reverse('questions')
        self.user = User.objects.create_user(username='testuser', password='Testpass123!')

        # Bir nechta savollar va javoblar yaratamiz
        self.question1 = Question.objects.create(text='Test savol 1', direction='math')
        # Agar javob modeli qo‘shilgan bo‘lsa
        Answer.objects.create(
            question=self.question1, 
            text='Javob 1', 
            score_math=1,
            score_logic=0,
            score_creativity=0,
            score_communication=0,
            score_leadership=0
        )

    def test_get_questions(self):
        response = self.client.get(self.question_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(len(response.data) > 0)
        self.assertIn('answers', response.data[0])  # Javoblar mavjudligini tekshirish

class ResultTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='Testpass123!')
        self.result_url = reverse('result-create')
        self.client.login(username='testuser', password='Testpass123!')

    def test_create_result_authenticated(self):
        self.client.force_authenticate(user=self.user)
        data = {
            "math_score": 10,
            "logic_score": 8,
            "creative_score": 7,
            "communication_score": 6,
            "leadership_score": 5
        }
        response = self.client.post(self.result_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['math_score'], 10)

    def test_create_result_unauthenticated(self):
        self.client.logout()
        data = {
            "math_score": 10,
            "logic_score": 8,
            "creative_score": 7,
            "communication_score": 6,
            "leadership_score": 5
        }
        response = self.client.post(self.result_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
