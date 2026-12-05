# API Automation - Task Data Fetcher

A Python automation project that fetches task data
from the JSONPlaceholder API, filters tasks, and
exports the results into CSV files.

## Features

- Fetch task data using Python Requests
- Handle API errors
- Filter completed and incomplete tasks
- Export data into CSV files
- Organize code using separate Python modules

## Project Structure

API-Automation/
├── main.py
├── api_client.py
├── task_filters.py
├── csv_exporter.py
└── exports/

## Technologies Used

- Python
- Requests
- CSV
- JSONPlaceholder API

## How to Run

1. Activate the virtual environment.
2. Install Requests:

   pip install requests

3. Run the application:

   python main.py

## Output

The application generates three CSV files:

- tasks.csv
- completed_tasks.csv
- incomplete_tasks.csv