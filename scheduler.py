from apscheduler.schedulers.background import BackgroundScheduler
from scraper import scrape_quotes, save_quotes

scheduler = BackgroundScheduler()

def scheduled_job():
    from app import app

    print("Running scheduled scraper...")

    with app.app_context():
        data = scrape_quotes()
        save_quotes(data)

    print("Quotes saved successfully!")

scheduler.add_job(scheduled_job, "interval", minutes=1)


