from pathlib import Path

# Main project folder
project_name = "task_management_system"

# Folder structure
folders = [
    "routers",
    "templates",
    "static/css",
    "static/js",
]

# Files to create
files = [
    "main.py",
    "database.py",
    "models.py",
    "schemas.py",
    "auth.py",
    "requirements.txt",
    "routers/auth.py",
    "routers/tasks.py",
    "templates/base.html",
    "templates/signup.html",
    "templates/login.html",
    "templates/dashboard.html",
    "templates/create_task.html",
    "templates/edit_task.html",
    "templates/task_detail.html",
    "static/css/style.css",
    "static/js/app.js",
    "task_management.db",
]

def create_project():
    # Create main project folder
    project_path = Path(project_name)
    project_path.mkdir(exist_ok=True)

    # Create subfolders
    for folder in folders:
        (project_path / folder).mkdir(parents=True, exist_ok=True)

    # Create files
    for file in files:
        file_path = project_path / file

        if not file_path.exists():
            file_path.parent.mkdir(parents=True, exist_ok=True)

            # Create an empty SQLite database file
            if file == "task_management.db":
                import sqlite3
                connection = sqlite3.connect(file_path)
                connection.close()
            else:
                file_path.touch()

            print(f"Created: {file_path}")
        else:
            print(f"Already exists: {file_path}")

    print("\nProject structure created successfully!")

if __name__ == "__main__":
    create_project()