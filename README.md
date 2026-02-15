Text Sentiment Processor
========================

This small Python project scans text files under `text_files/`, computes a simple
sentiment score per comment line, and saves results into a MySQL database
named `text_processor` table `comments`.

Setup
-----

- Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

- Provide MySQL connection info using environment variables or command-line args:

Environment variables (optional): `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_PORT`

Run
---

```powershell
python text_sentiment.py --create-samples
```

By default the script will create sample files if the `text_files` folder is missing
or empty. The script will create the `text_processor` database and the `comments`
table if they do not exist, then process all `.txt` files in parallel using
`multiprocessing.Pool`.

Notes
-----
- Each worker process opens its own database connection (safe for multiprocessing).
- Change DB credentials with `--host`, `--user`, `--password`, `--port`.
