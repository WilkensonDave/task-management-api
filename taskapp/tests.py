from django.test import TestCase
from users.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from taskapp.models import Project, ProjectMember, ProjectTask, TaskComment
from rest_framework.serializers import Serializer
from datetime import date
from taskapp.api.serializers import ProjectMemberSerializer, ProjectTaskSerializer, TaskCommentSerializer, ProjectSerializer
user = get_user_model()
# Create your tests here.

class ProjectTestCase(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(email="dave@gmail.com", password="dave@12345", username="Dave")
        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )
        
        self.project = Project.objects.create(name="Web Development", owner=self.user)
    
    def test_create_project(self):
        data = {
            "name":"Backend Project",
            "owner":self.user
        }
        
        response = self.client.post(reverse("createproject"), data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_get_single_project(self):
        response = self.client.get(reverse("project", args=(self.project.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_project_list(self):
        response = self.client.get(reverse("projects"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_delete_single_project(self):
        response = self.client.delete(reverse("project", args=(self.project.id,)))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

class ProjectMemberTestCase(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(email="dave@gmail.com", password="dave@12345", username="Dave")
        refresh = RefreshToken.for_user(self.user1)
        self.access_token = str(refresh.access_token)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )
        
        self.project = Project.objects.create(name="Web Development", owner=self.user1)
        self.user2 = User.objects.create_user(email="wil@gmail.com", password="wil@12345", username="wil")
        self.user3 = User.objects.create_user(email="bob@gmail.com", password="bob@12345", username="bob")
        self.project_member = ProjectMember.objects.create(project=self.project, user=self.user3, role="member")
    
    def test_create_project_member(self):
        
        data = {
            "project":self.project,
            "user":self.user2,
            "role":"member"
        }
        
        response = self.client.post(reverse("createproject-member", args=(self.project.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    
    def test_list_project_member(self):
        response = self.client.get(reverse("project-members", args=(self.project.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_delete_project_member(self):
        response = self.client.delete(reverse("project-member", args=(self.project_member.id,)))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

class ProjectTaskTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="dave@gmail.com", password="dave@12345", username="Dave")
        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )
        
        self.project = Project.objects.create(name="Web Development", owner=self.user)
        self.user1 = User.objects.create_user(email="wil@gmail.com", password="wil@12345", username="wil")
        self.project_member = ProjectMember.objects.create(project=self.project, user=self.user1, role="member")
        self.task = ProjectTask.objects.create(project=self.project, 
            title="make the website responsive", assigned_to=self.project_member, due_date="2026-06-06")
        
    def test_create_project_task(self):
        
        data ={
            "project":self.project.id,
            "title":"Design the front end",
            "assigned_to":self.project_member.id,
            "due_date": "2026-06-05",
            "status":"todo"
        }

        response = self.client.post(reverse("create-project-task", args=(self.project.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    
    def test_list_of_project_tasks(self):
        response = self.client.get(reverse("project-tasks", args=(self.project.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_single_project_task(self):
        response = self.client.get(reverse("project-task", args=(self.task.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_delete_single_project_task(self):
        response = self.client.delete(reverse("project-task", args=(self.task.id,)))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
    
    def test_update_single_project_task(self):
        data ={
            "project":self.project.id,
            "title":"Design the front end and work on the responsiveness",
            "assigned_to":self.project_member.id,
            "due_date": "2026-06-05",
            "status":"todo"
        }
        
        response = self.client.put(reverse("project-task", args=(self.task.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    

class TaskCommentTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="dave@gmail.com", password="dave@12345", username="Dave")
        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )
        
        self.project = Project.objects.create(name="Web Development", owner=self.user)
        self.user1 = User.objects.create_user(email="wil@gmail.com", password="wil@12345", username="wil")
        self.user2 = User.objects.create_user(email="Daril@gmail.com", password="Daril@12345", username="Daril")
        self.project_member = ProjectMember.objects.create(project=self.project, user=self.user1, role="member")
        self.task = ProjectTask.objects.create(project=self.project, 
            title="make the website responsive", assigned_to=self.project_member, due_date="2026-06-06")
        
        self.comment = TaskComment.objects.create(task=self.task, user=self.user1, content="Please complete this project on time.")
    
    def test_create_task_comment(self):
        data ={
            "task":self.task.id,
            "user":self.user2.pk,
            "content":"I have already completed the project"
        }
        
        response = self.client.post(reverse("create-task-comment", args=(self.task.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_get_task_user_comment_lists(self):
        response = self.client.get(reverse("task-user-comments", args=(self.user2.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    
    def test_get_comment(self):
        response = self.client.get(reverse("task-comment", args=(self.comment.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_task_comments(self):
        response = self.client.get(reverse("task-comments", args=(self.task.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def  test_delete_task_comment(self):
        response = self.client.delete(reverse("task-comment", args=(self.comment.id,)))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

