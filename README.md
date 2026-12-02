# Tasky - Backend

Welcome to Tasky! A task management application where users can organise their personal tasks, manage deadlines and keep track of their progress. This repository contains the backend of Tasky, which was built using Django.

## Planning/Agile

When planning this project, I wanted to create a simple task management app where users could create an account and manage their daily tasks in one place.

From this idea I was able to create several user stories, such as:

- As a user, I can create an account so I can manage my own tasks.
- As a user, I can create tasks so I can keep track of what I need to do.
- As a user, I can edit or delete my tasks.
- As a user, I can set deadlines and priorities for my tasks.
- As a user, I can see which of my tasks are overdue.

I used GitHub Projects to organise my user stories and split the development of the project into sprints.

[Agile Project Board](https://github.com/users/Yahya-H-Mohamed/projects/5/views/1)

## Features

- Users are able to register, log in and log out.
- Registered users can create, view, edit and delete their own tasks.
- Tasks can be assigned a due date, priority, category and status.
- Tasks that have passed their due date and have not been completed are automatically marked as overdue.
- Users cannot access or change tasks belonging to other users.
- Admin users can manage users and tasks through the Django admin panel.

## Database Models

### User

I used Django's built-in User model to manage user accounts.

### Task

I created a custom Task model which contains the following fields:

- Owner
- Title
- Description
- Due date
- Priority
- Category
- Status
- Created at
- Updated at

Each task belongs to one user, but a user can have multiple tasks.

## Packages and Technologies

- Python 3.12
- Django
- Django REST Framework
- Django CORS Headers
- Python Dotenv
- SQLite
- Git
- GitHub

## Testing

### Manual Testing

I tested the backend locally using the Django REST Framework API and PowerShell. I created two separate accounts to test that users could only access their own tasks.

| Test                                   | Expected Result                      | Result |
| -------------------------------------- | ------------------------------------ | ------ |
| Register an account                    | Account is created                   | Pass   |
| Log in with correct details            | Token is returned                    | Pass   |
| Log in with incorrect details          | Login is rejected                    | Pass   |
| Create a task                          | Task is created                      | Pass   |
| View tasks                             | User's tasks are displayed           | Pass   |
| Edit a task                            | Changes are saved                    | Pass   |
| Delete a task                          | Task is removed                      | Pass   |
| Set a due date in the past             | Incomplete task is marked as overdue | Pass   |
| Complete an overdue task               | Task is no longer overdue            | Pass   |
| Create a task without a title          | Validation error                     | Pass   |
| Create a task with an invalid priority | Validation error                     | Pass   |
| View tasks from a second account       | Other user's tasks are hidden        | Pass   |
| Access another user's task             | 404 error                            | Pass   |
| Edit another user's task               | 404 error                            | Pass   |
| Delete another user's task             | 404 error                            | Pass   |
| Log out                                | Token is deleted                     | Pass   |
| Access tasks after logging out         | 401 error                            | Pass   |
| Log in to Django admin                 | Admin panel is displayed             | Pass   |

### Automated Testing

As for automated testing, I created tests in the `tasks/tests.py` file.

- `test_register_user`: Checks that a user can register.
- `test_password_mismatch`: Checks that passwords must match when registering.
- `test_login`: Checks that a user can log in.
- `test_unauthenticated_access`: Checks that users must be logged in to access tasks.
- `test_create_task`: Checks that a task can be created.
- `test_view_tasks`: Checks that tasks can be viewed.
- `test_view_task_detail`: Checks that an individual task can be viewed.
- `test_edit_task`: Checks that a task can be edited.
- `test_delete_task`: Checks that a task can be deleted.
- `test_missing_title`: Checks that a task requires a title.
- `test_overdue_task`: Checks that an incomplete task is marked as overdue.
- `test_completed_task_not_overdue`: Checks that completed tasks are not marked as overdue.
- `test_other_user_cannot_view_task`: Checks that users cannot view another user's task.
- `test_other_user_cannot_edit_task`: Checks that users cannot edit another user's task.
- `test_other_user_cannot_delete_task`: Checks that users cannot delete another user's task.

To run the automated tests:

`python manage.py test`

All 15 automated tests passed.

## Local Deployment

Steps for local deployment:

1. Clone this repository:

   `git clone https://github.com/Yahya-H-Mohamed/Tasky-Backend`

2. Open the project folder:

   `cd Tasky-Backend`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate the virtual environment (Windows PowerShell):

   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Create a `.env` file containing a unique Django secret key and set `DEBUG=True` for local development.

7. Apply migrations:

   `python manage.py migrate`

8. Create a superuser if admin access is needed:

   `python manage.py createsuperuser`

9. Run the development server:

   `python manage.py runserver`

## Frontend Repository

[Tasky Frontend](https://github.com/Yahya-H-Mohamed/Tasky-Frontend)

## Credits

- [Django Documentation](https://docs.djangoproject.com/en/5.2/) - Reference for Django models and user authentication.
- [Django REST Framework Documentation](https://www.django-rest-framework.org/) - Reference for serializers, views, permissions and API testing.