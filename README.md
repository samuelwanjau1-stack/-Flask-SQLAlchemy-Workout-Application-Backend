Workout Tracker API
The Workout Tracker API is a robust Flask-based backend application designed to manage fitness routines. It allows users to track specific exercises, log workout sessions with durations and notes, and manage the relationship between various movements and completed routines. Built with Flask-SQLAlchemy for database management and Marshmallow for data serialization, the project ensures data integrity through strict model validations and schema constraints, making it a reliable tool for personal health data management.

Installation and Setup
To get the project running locally, first ensure you have Python installed, then follow these steps:

Install Dependencies: Run pipenv install to install all required packages from the Pipfile.

Enter Virtual Environment: Run pipenv shell to activate the project environment.

Initialize Database: Run export FLASK_APP=server/app.py followed by flask db init, flask db migrate -m "initial migration", and flask db upgrade to build the SQLite database and tables.

Seed Data: Populate the tables with sample data by running python server/seed.py.

Run Instructions
To start the API, run the command python server/app.py from your terminal. If you find that the default port is occupied, you can force the server to run on an alternative port by using the command flask run --port=8000. You can then verify the application is active by visiting [http://127.0.0.1:8000/workouts](http://127.0.0.1:8000/workouts) in your browser to view the seeded JSON data.

API Endpoints
The API provides the following functional endpoints for data interaction:

GET /: Returns a simple "API is Live" message to verify server status.

GET /workouts: Retrieves a list of all logged workout sessions in JSON format.

POST /workouts: Creates a new workout session; requires a JSON body with date (string) and duration_minutes (positive integer).

GET /exercises: Returns a list of all available exercises, including their categories and equipment requirements.

GET /workouts/<int:id>: Retrieves the details of a specific workout session by its ID.

DELETE /workouts/<int:id>: Permanently removes a specific workout session from the database.

Dependencies and Testing
All project dependencies, including Flask, Flask-SQLAlchemy, Flask-Migrate, SQLAlchemy-Serializer, and Marshmallow, are managed within the Pipfile. For quality assurance, the project includes automated test files (if applicable in your server/testing folder) which can be executed using pytest to ensure all validations and relationships are functioning as expected.