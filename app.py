import os
import pandas as pd
from flask import send_file
from flask import Flask
from config import Config
from models import db, Quote
from scraper import scrape_quotes, save_quotes
from scheduler import scheduler

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

    data = scrape_quotes()
    save_quotes(data)


@app.route("/")
def home():
    quotes = Quote.query.all()

    return "<br><br>".join(
        [f"<b>{q.author}</b>: {q.text}" for q in quotes]
    )

@app.route("/export")
def export_csv():
    quotes = Quote.query.all()

    data = []
    for q in quotes:
        data.append({
            "Author": q.author,
            "Quote": q.text
        })

    export_path = os.path.join("exports", "quotes.csv")

    df = pd.DataFrame(data)
    df.to_csv(export_path, index=False)

    return send_file(export_path, as_attachment=True)


if __name__ == "__main__":
    scheduler.start()
    app.run(debug=True)