from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Task


class TaskAPITestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )

        self.admin = User.objects.create_user(
            username="adminuser",
            password="adminpass123",
            is_staff=True
        )

        self.task = Task.objects.create(
            title="Test Task",
            description="Test Description",
            completed=False,
            user=self.user
        )

        self.token_url = reverse('token_obtain_pair')
        self.tasks_url = reverse('tasks_list')

    def authenticate(self, username, password):
        response = self.client.post(self.token_url, {
            "username": username,
            "password": password
        })
        token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_user_can_list_own_tasks(self):
        self.authenticate("testuser", "testpass123")
        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)

    def test_admin_can_see_all_tasks(self):
        self.authenticate("adminuser", "adminpass123")
        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_task(self):
        self.authenticate("testuser", "testpass123")
        data = {
            "title": "New Task",
            "description": "New Description",
            "completed": False
        }
        response = self.client.post(self.tasks_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_task(self):
        self.authenticate("testuser", "testpass123")
        url = reverse('tasks_detail', args=[self.task.id])
        response = self.client.put(url, {
            "title": "Updated Task",
            "description": "Updated Description",
            "completed": True
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_task(self):
        self.authenticate("testuser", "testpass123")
        url = reverse('tasks_detail', args=[self.task.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_filter_completed(self):
        self.authenticate("testuser", "testpass123")
        response = self.client.get(self.tasks_url + "?completed=false")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthenticated_access_denied(self):
        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)