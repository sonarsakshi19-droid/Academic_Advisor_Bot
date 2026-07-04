# Academic Advisor Bot

A web-based college management system built with Python, Flask, MySQL, HTML, and CSS.

## Features

- **Admin Module**: Manage users, courses, and schedules.
- **Faculty Module**: Track attendance, manage assignments.
- **Student Module**: View attendance, results, timetables, and assignments.

## Setup Instructions

1. **Install Python**: Ensure Python 3.7+ is installed.

2. **Install MySQL**: Download and install MySQL Server. Create a database user.

3. **Clone or Download the Project**:
   - Place the project in `c:\Users\Shreevani\Desktop\miniproject`

4. **Create Virtual Environment**:
   ```
   python -m venv venv
   ```

5. **Activate Virtual Environment**:
   - On Windows: `.\venv\Scripts\activate`

6. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

7. **Configure Database**:
   - Update `config.py` with your MySQL credentials.
   - Run `python setup_db.py` to create the database and tables.

8. **Run the Application**:
   ```
   python run.py
   ```

9. **Access the App**:
   - Open `http://127.0.0.1:5000` in your browser.

## Usage

- Login with appropriate credentials.
- Admins can add users and courses.
- Faculty can manage attendance and assignments.
- Students can view their data.

## Project Structure

- `app/`: Main application code
  - `templates/`: HTML templates
  - `static/`: CSS and static files
- `config.py`: Configuration
- `run.py`: Entry point
- `setup_db.py`: Database setup