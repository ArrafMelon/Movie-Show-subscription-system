# STREAMAX

A movie and TV streaming subscription web application built with Flask and SQLite.

Streamax comes from **"Stream to the Max"** and **"Relax"**, reflecting our goal of providing users with a convenient and enjoyable streaming experience through a simple, relaxing interface.

## Features

- User registration and login
- User and Admin accounts with different permissions
- Movie and TV show browsing
- Media search and filtering
- Subscription plans
- User watchlists
- Personalized recommendations
- User dashboards
- Admin dashboard and media management
- User support and complaint management
- User ban and appeal management

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Bootstrap

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/ArrafMelon/Movie-Show-subscription-system.git
cd Movie-Show-subscription-system
```

### 2. Install dependencies

Make sure Python is installed on your machine.

(Optional but recommended) Create and activate a virtual environment:

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Initialize the Database

Run the database initialization script to create the database and insert the initial data:

```bash
python init_db.py
```

The initialization script sets up `subscription.db` and populates it with the initial data required for the application, including:

- A sample User account
- An Admin account
- Movie and TV show records
- Other required database records

This allows the application to be tested immediately without manually entering all the initial data.

**Admin Accounts:** Admin accounts cannot be created through the regular registration page for security reasons. If additional Admin accounts are needed, they must be manually added through `init_db.py`.

To add another Admin account, open `init_db.py` and add another Admin user entry in the section where the initial user accounts are inserted into the database. Include the Admin's name, email, password, and account type (`Admin`). Run the initialization script again to apply the changes.

Regular users can create their own accounts through the registration page.

Refer to `init_db.py` for the initial account credentials used for testing.

### 4. Run the application

Start the Flask application:

```bash
python3 app.py
```

On Windows:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## Database

Streamax uses SQLite, with the database stored locally in `subscription.db`.

The database contains tables for user accounts, media, watchlists, subscriptions, complaints, and other application features.

The database is initialized through `init_db.py`.

## Notes

- The database is local to each installation.
- Run the database initialization script before launching the application for the first time.
- Admin accounts are created through the initialization script and cannot be registered through the public registration page.
- Do not commit personal credentials or sensitive information to the repository.

## Contributors

Developed as a group project.