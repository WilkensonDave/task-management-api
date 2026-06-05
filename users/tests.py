from django.test import TestCase
from users.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse

# Create your tests here.

class RegisterTestCase(APITestCase):
    def test_register(self):
        data = {
            "username":"testcase",
            "email":"testcase@gmail.com",
            "password":"testcase@12345",
            "password2":"testcase@12345"
        }
        response = self.client.post(reverse("register"), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

class LoginTestCase(APITestCase):
    def setUp(self):
        self.user  = User.objects.create_user(email="test1@gmail.com", password="test@12345", username="test")
    
    def test_login(self):
        data = {
            "email":"test1@gmail.com",
            "password":"test@12345",
            "username":"test"
        }
        
        response = self.client.post(reverse("token_obtain_pair"), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
