# Automated Web Scraper with Scheduler

## Description
This project automatically scrapes quotes from a website, stores them in a SQLite database, displays them in a Flask web application, schedules automatic scraping using APScheduler, and exports the data to a CSV file.

## Features

- Web scraping using BeautifulSoup
- Automatic scheduling with APScheduler
- SQLite database storage
- Flask web interface
- CSV export
- Duplicate prevention

## Technologies Used

- Python
- Flask
- BeautifulSoup
- Requests
- SQLite
- APScheduler
- Pandas

## How to Run

1. Create a virtual environment
2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```

4. Open:

```
http://127.0.0.1:5000
```

## Author

Anushka Teotia