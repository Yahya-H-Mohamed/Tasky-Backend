from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class AuthenticationTests(APITestCase):
    """Tests for user registration and authentication."""

    def test_register_user(self):
        data = {
            'username': 'newuser',
            'password': 'ExampleTest123!',
            'password_confirm': 'ExampleTest123!',
        }

        response = self.client.post('/api/register/', data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            User.objects.filter(username='newuser').exists()
        )

    def test_password_mismatch(self):
        data = {
            'username': 'newuser',
            'password': 'ExampleTest123!',
            'password_confirm': 'DifferentPassword123!',
        }

        response = self.client.post('/api/register/', data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login(self):
        User.objects.create_user(
            username='exampleuser',
            password='ExampleTest123!'
        )

        data = {
            'username': 'exampleuser',
            'password': 'ExampleTest123!',
        }

        response = self.client.post('/api/login/', data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)

    def test_unauthenticated_access(self):
        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )


class TaskTests(APITestCase):
    """Tests for task functionality and permissions."""

    def setUp(self):
        self.user = User.objects.create_user(username='exampleuser')
        self.other_user = User.objects.create_user(username='otheruser')

        self.client.force_authenticate(user=self.user)

        self.task = Task.objects.create(
            owner=self.user,
            title='Example task',
            due_date=timezone.localdate() + timedelta(days=1)
        )

    def test_create_task(self):
        data = {
            'title': 'New task',
            'due_date': timezone.localdate().isoformat(),
            'priority': 'high',
        }

        response = self.client.post('/api/tasks/', data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2)

    def test_view_tasks(self):
        response = self.client.get('/api/tasks/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_view_task_detail(self):
        response = self.client.get(
            f'/api/tasks/{self.task.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Example task')

    def test_edit_task(self):
        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            {'status': 'completed'}
        )

        self.task.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.task.status, 'completed')

    def test_delete_task(self):
        response = self.client.delete(
            f'/api/tasks/{self.task.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )
        self.assertEqual(Task.objects.count(), 0)

    def test_missing_title(self):
        data = {
            'due_date': timezone.localdate().isoformat(),
        }

        response = self.client.post('/api/tasks/', data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_overdue_task(self):
        self.task.due_date = timezone.localdate() - timedelta(days=1)
        self.task.save()

        self.assertTrue(self.task.is_overdue)

    def test_completed_task_not_overdue(self):
        self.task.due_date = timezone.localdate() - timedelta(days=1)
        self.task.status = 'completed'
        self.task.save()

        self.assertFalse(self.task.is_overdue)

    def test_other_user_cannot_view_task(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.get(
            f'/api/tasks/{self.task.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_other_user_cannot_edit_task(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            {'title': 'Changed task'}
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_other_user_cannot_delete_task(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.delete(
            f'/api/tasks/{self.task.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
