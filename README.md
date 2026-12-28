# Coffee Rating Application ☕

A simple coffee voting application built using Python Flask, SQLite, HTML, CSS, and JavaScript.

## Features

- Displays 6 different coffee items.
- Vote for your favourite coffee.
- Stores votes in SQLite database.
- Updates votes instantly without page reload.
- Sorts coffees by highest votes.
- Highlights the leading coffee.
- Returns 404 for unknown coffee IDs.
- Saves votes even after server restart.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

```text
coffee-rating-app/
│
├── app.py
├── index.html
├── style.css
├── script.js
├── README.md
└── coffee.db
```

## Installation

1. Install Python.
2. Open the project folder in VS Code.
3. Install Flask:

```bash
python -m pip install flask
```

## Run the Application

Run this command:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## API Routes

- GET `/items` - Displays all coffee items.
- POST `/items/<id>/vote` - Adds one vote to a coffee item.

## Database

SQLite stores coffee names and vote counts. Votes are preserved after restarting the server.

## Author

Hemavathi Patil