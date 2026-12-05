# Tasky - Backend

Welcome to the Tasky backend!

Tasky is a personal task management application that allows users to organise their tasks, deadlines and priorities in one place. The backend was developed using Django and Django REST Framework to provide an API that handles user authentication, task management and data storage.

[View the live website](https://tasky-frontend-ctgo.onrender.com)

[View the deployed backend](https://tasky-backend-f7d2.onrender.com/api/tasks/)

[View the frontend repository](https://github.com/Yahya-H-Mohamed/Tasky-Frontend)

[View the Django admin panel](https://tasky-backend-f7d2.onrender.com/admin/)

## Table of Contents

- [Project Goals](#project-goals)
- [Agile Planning](#agile-planning)
- [Database Design](#database-design)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Testing](#testing)
- [Bugs](#bugs)
- [Deployment](#deployment)
- [Security](#security)
- [Version Control](#version-control)
- [Future Improvements](#future-improvements)
- [Credits](#credits)

## Project Goals

The aim of the backend is to provide a secure and reliable API that allows the Tasky frontend to communicate with the database.

The main goals of the backend are:

- Allow users to register and authenticate their accounts.
- Allow users to create, view, edit and delete tasks.
- Store user and task information in a database.
- Allow tasks to be organised by priority, category and status.
- Automatically identify overdue tasks.
- Validate information received from the frontend.
- Ensure users can only access and manage their own tasks.
- Provide appropriate responses when requests succeed or fail.

## Agile Planning

GitHub Projects was used to plan and manage the development of Tasky using Agile methodology. User stories were organised into Todo, In Progress and Done columns to track development progress.

[View the GitHub Projects board](https://github.com/users/Yahya-H-Mohamed/projects/5/views/1)

### Sprints

The project was divided into four sprints:

- Sprint 1 - Planning and design.
- Sprint 2 - Backend development.
- Sprint 3 - Frontend development.
- Sprint 4 - Deployment, testing and documentation.

### User Stories

The following user stories relate to the backend development:

- As a user, I want to register an account so that I can manage my personal tasks. (Sprints 2 and 3)
- As a user, I want to log in so that I can access my tasks. (Sprints 2 and 3)
- As a user, I want to log out securely. (Sprints 2 and 3)
- As a user, I want to view my personal tasks. (Sprints 2 and 3)
- As a user, I want to create tasks. (Sprints 2 and 3)
- As a user, I want to edit my tasks. (Sprints 2 and 3)
- As a user, I want to delete tasks that I no longer need. (Sprints 2 and 3)
- As a user, I want to manage the status of my tasks. (Sprints 2 and 3)
- As a user, I want to set task priorities. (Sprints 2 and 3)
- As a user, I want to categorise my tasks. (Sprints 2 and 3)
- As a user, I want to identify overdue tasks. (Sprints 2 and 3)
- As a user, I want my tasks to remain private. (Sprint 2)

## Database Design

SQLite was used during local development and PostgreSQL was used for the deployed application. The production database is hosted using Neon. The application uses Django's built-in User model and a custom Task model.

### User Model

Django's built-in User model is used to store user account information and provide authentication functionality.

### Task Model

The Task model was created to store the information associated with each task.

The model contains the following fields:

- Owner - A foreign key linking the task to its user.
- Title - A required text field with a maximum length of 200 characters.
- Description - An optional text field.
- Due date - A required date field.
- Priority - Low, Medium or High.
- Category - Personal, Work, Study or Other.
- Status - To Do, In Progress or Completed.
- Created at - Automatically records when the task was created.
- Updated at - Automatically records when the task was last updated.

Each task belongs to one user, and a user can have multiple tasks. If a user is deleted, their associated tasks are also deleted.

Tasks are ordered by their due date, with more recently created tasks displayed first when due dates are the same.

### Overdue Logic

The Task model contains a custom property called is_overdue. A task is considered overdue when its due date is earlier than the current date and its status is not Completed. This value is calculated automatically and returned through the API rather than being stored as a separate database field.

## Features

### Registration

- Allows new users to create an account.
- Requires a username, password and password confirmation.
- Prevents duplicate usernames.
- Validates passwords using Django's password validators.
- Prevents registration when passwords do not match.
- Stores passwords securely using Django's password hashing functionality.

### Login

- Allows registered users to authenticate using their username and password.
- Returns an authentication token and username when login is successful.
- Rejects incorrect login credentials.

### Logout

- Allows authenticated users to log out.
- Deletes the user's authentication token.
- Prevents further authenticated requests using the deleted token.

### Task Management

The API provides full CRUD functionality:

- Create - Allows authenticated users to create new tasks.
- Read - Allows users to retrieve their personal tasks and individual task details.
- Update - Allows users to edit existing tasks.
- Delete - Allows users to remove tasks they no longer need.

Task ownership is assigned automatically using the authenticated user when a task is created.

### Task Organisation

The API supports the following task priorities:

- Low.
- Medium.
- High.

The following categories are available:

- Personal.
- Work.
- Study.
- Other.

Tasks can have the following statuses:

- To Do.
- In Progress.
- Completed.

The API returns this information to the frontend, where users can search and filter their tasks.

### Serializers

Django REST Framework serializers are used to validate incoming information and convert database records into JSON responses.

The application uses two custom serializers:

- TaskSerializer - Handles task information and validation, including the calculated overdue value.
- RegisterSerializer - Handles account registration, password validation and password confirmation.

Task ownership and automatically generated fields cannot be changed directly through the task serializer.

### Views and Permissions

Class-based views and generic views are used to handle API requests.

The application uses the following views:

- TaskList - Allows users to retrieve and create tasks.
- TaskDetail - Allows users to retrieve, update and delete individual tasks.
- RegisterView - Handles account registration.
- LoginView - Handles authentication and returns a token.
- LogoutView - Deletes the authentication token.

Registration and login are available to unauthenticated users. Task management and logout require authentication.

Task queries are filtered using the authenticated user to ensure users cannot access tasks belonging to other accounts.

### Django Admin

Django's built-in administration panel is used to manage users and tasks.

The task administration panel allows administrators to:

- View existing tasks and their owners.
- View task due dates, priorities and statuses.
- Search for tasks by title or owner.
- Filter tasks by priority, category and status.
- Manage database records.

## Technologies Used

### Languages

- Python.
- SQL.

### Frameworks and Libraries

- Django - Used to develop the backend application.
- Django REST Framework - Used to create the API.
- Django CORS Headers - Used to control cross-origin requests.
- Python Dotenv - Used to load local environment variables.
- Gunicorn - Used to run the deployed Django application.
- WhiteNoise - Used to serve static files.
- Psycopg - Used to connect Django to PostgreSQL.
- DJ Database URL - Used to configure the production database connection.

### Databases

- SQLite - Used during local development.
- PostgreSQL - Used for the deployed application.

### Other Tools

- Visual Studio Code - Used to write and edit code.
- PowerShell - Used to run commands and manually test API requests.
- Git - Used for version control.
- GitHub - Used to store the project repository.
- GitHub Projects - Used for Agile project management.
- Pycodestyle - Used to check Python code against PEP8 standards.
- Neon - Used to host the PostgreSQL database.
- Render - Used to deploy the backend application.

## Testing

Manual and automated testing were carried out during development. The deployed backend was also tested to ensure its functionality matched the development version.

### Manual Authentication Testing

API requests were made using PowerShell to test authentication functionality.

- Registered a new user using valid information. The account was created successfully.
- Logged in using valid credentials. An authentication token and username were returned.
- Attempted to log in using an incorrect password. The API rejected the request.
- Used the authentication token to access protected task data. The request was successful.
- Logged out and attempted to access tasks using the previous token. The API rejected the request with a 401 response.

### Manual Task Management Testing

Authenticated API requests were made to test task management functionality.

- Created a task using valid information. The task was saved and returned by the API.
- Retrieved the task list and checked that the newly created task was displayed.
- Updated an existing task's title and status. The changes were saved and returned correctly.
- Attempted to create a task without a title and with an invalid priority. The API rejected the invalid requests with a 400 response.
- Changed an incomplete task's due date to a date in the past. The API returned the overdue value as true.
- Changed the overdue task's status to Completed. The overdue value changed to false.
- Deleted an existing task and retrieved the task list again. The deleted task was no longer returned.

### Manual Task Privacy Testing

Two separate user accounts were used to test task ownership and permissions.

- Created a task using the first account and retrieved the task list using the second account. The first user's task was not returned.
- Attempted to retrieve, edit and delete the first user's task using the second account. The API rejected these requests with 404 responses.
- Retrieved the task list using the original account. The task remained available.

### Automated Testing

Django REST Framework's APITestCase was used to create automated tests for authentication, task management and permissions.

The tests are located in tasks/tests.py.

The following functionality was tested:

**Authentication**

- User registration.
- Password confirmation mismatch.
- User login.
- Unauthenticated access to protected resources.

**Task Management**

- Creating a task.
- Retrieving the task list.
- Retrieving an individual task.
- Editing a task.
- Deleting a task.
- Validation when a task title is missing.
- Identifying overdue tasks.
- Ensuring completed tasks are not marked as overdue.

**Task Privacy**

- Preventing users from viewing another user's task.
- Preventing users from editing another user's task.
- Preventing users from deleting another user's task.

The automated tests can be run using:

```bash
python manage.py test
```

All 15 automated tests passed during local development.

### Django Admin Testing

The administration panel was tested locally and on the deployed backend.

- Created a superuser and logged into the administration panel.
- Checked that users and tasks were displayed.
- Checked that task records were associated with the correct owners.
- Confirmed that the deployed administration panel loaded with its styling.
- Logged out of the administration panel.

### Code Validation

Pycodestyle was used to check the Python code against PEP8 standards.

The following command was used:

```bash
python -m pycodestyle tasks tasky manage.py --exclude=migrations,__pycache__
```

The initial check identified missing newlines at the end of several Python files. These issues were corrected.

Django's system check command was also used during development:

```bash
python manage.py check
```

### Deployed Application Testing

The deployed backend was tested using the deployed frontend, Django admin and the Neon database.

- Registered and logged into production accounts.
- Tested creating, viewing, editing and deleting tasks.
- Checked that production database records reflected changes made through the frontend.
- Tested task ownership using separate accounts.
- Confirmed that unauthenticated requests to the task API were rejected.
- Confirmed that the Django administration panel worked on the deployed backend.
- Tested CORS using the deployed frontend origin and an unapproved origin. The approved origin received the appropriate CORS response header, while the unapproved origin did not.

The deployed backend behaved as expected during these tests.

## Bugs

The following issues were encountered during development and deployment:

- Missing newlines at the end of several Python files were identified during code validation. These were fixed.
- The initial allowed hostname configuration did not match the hostname assigned by Render. This was fixed by updating the ALLOWED_HOSTS environment variable.
- An incorrectly formatted database connection string caused an error when connecting to the production database. This was fixed by using the correct PostgreSQL connection string.
- A database hostname resolution issue was encountered when creating the production superuser. The connection was established and the superuser was created successfully.

## Deployment

### Local Deployment

To run the backend locally on Windows:

1. Clone the repository:

   ```bash
   git clone https://github.com/Yahya-H-Mohamed/Tasky-Backend.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Tasky-Backend
   ```

3. Create a virtual environment using Python 3.12:

   ```powershell
   py -3.12 -m venv venv
   ```

4. Activate the virtual environment:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a .env file in the root directory and add the following environment variables:

   ```env
   SECRET_KEY=your-local-secret-key
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
   ```

   Replace the example secret key with your own securely generated Django secret key.

7. Apply the database migrations:

   ```bash
   python manage.py migrate
   ```

8. Create a superuser if access to the administration panel is required:

   ```bash
   python manage.py createsuperuser
   ```

9. Start the development server:

   ```bash
   python manage.py runserver
   ```

10. The backend will be available at:

    ```text
    http://127.0.0.1:8000/
    ```

11. Follow the local deployment instructions in the frontend repository to run the complete application.

SQLite is used automatically when a DATABASE_URL environment variable is not provided.

### Neon Database Deployment

Neon was used to create and host the PostgreSQL database for the deployed application.

The following steps were used:

1. Create an account on Neon.
2. Create a new project called Tasky.
3. Select PostgreSQL and the Frankfurt region.
4. Open the database connection settings.
5. Copy the PostgreSQL database connection string.
6. Store the connection string as the DATABASE_URL environment variable on Render.

The database connection string contains sensitive information and should not be committed to GitHub.

### Render Deployment

The backend was deployed using Render as a Web Service.

The following steps were used:

1. Log into Render.
2. Select New and then Web Service.
3. Connect the Tasky backend GitHub repository.
4. Select the main branch.
5. Leave the root directory blank.
6. Select Python as the runtime.
7. Select the Frankfurt region.
8. Select the Free instance type.
9. Set the build command to:

   ```bash
   bash build.sh
   ```

10. Set the start command to:

    ```bash
    gunicorn tasky.wsgi:application --bind 0.0.0.0:$PORT
    ```

11. Add the following environment variables:

    - SECRET_KEY - A securely generated production secret key.
    - DEBUG - False.
    - DATABASE_URL - The PostgreSQL connection string from Neon.
    - PYTHON_VERSION - 3.12.8.
    - ALLOWED_HOSTS - tasky-backend-f7d2.onrender.com.
    - CSRF_TRUSTED_ORIGINS - https://tasky-backend-f7d2.onrender.com.
    - CORS_ALLOWED_ORIGINS - https://tasky-frontend-ctgo.onrender.com.

    The deployed frontend origin was added after the frontend had been deployed.

12. Deploy the backend application.
13. Check the deployment logs to confirm that the application started successfully.
14. Test the deployed API and administration panel.
15. Connect the deployed frontend to the backend API and test the complete application.

### Build Script

A build.sh file was created to automate the steps required during deployment.

The build script performs the following actions:

- Installs the required Python dependencies.
- Collects Django static files.
- Applies database migrations.

Gunicorn is then used to run the deployed application.

### Production Superuser

A production superuser was created to allow access to the deployed Django administration panel. This was done using the local Django project with the production DATABASE_URL temporarily configured in PowerShell.

The following command was used:

```bash
python manage.py createsuperuser
```

The temporary database environment variable should be removed after creating the production superuser so that local development continues to use SQLite.

Production administrator credentials are not stored in the repository.

## Security

- Secret keys and database credentials are stored in environment variables.
- Local environment files and the SQLite database are excluded from Git using the .gitignore file.
- DEBUG is set to False in production.
- Allowed hosts are configured for the deployed backend.
- Passwords are securely hashed using Django's authentication system.
- Token authentication is used to protect API resources.
- Users can only access and manage their own tasks.
- Authentication tokens are deleted when users successfully log out.
- CORS is configured to allow the deployed frontend origin.
- The deployed application uses HTTPS.
- Secure session and CSRF cookies are enabled in production.

## Version Control

Git and GitHub were used throughout development. Changes were committed regularly with descriptive commit messages to track the development of the application.

## Future Improvements

The following features could be added in the future:

- Support for task attachments.
- Shared tasks between multiple users.
- Recurring tasks.
- Task reminder notifications.

The application uses free hosting services, which may cause delays when the backend has been inactive.

## Credits

- [Django Documentation](https://docs.djangoproject.com/) - For guidance on models, authentication and project configuration.
- [Django REST Framework Documentation](https://www.django-rest-framework.org/) - For serializers, views, permissions and API functionality.
- [Render Documentation](https://render.com/docs) - For guidance on deploying the application.
- [Neon Documentation](https://neon.tech/docs) - For configuring the PostgreSQL database.