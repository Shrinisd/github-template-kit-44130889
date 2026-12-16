# 2-ai-coding: Email Billing Invoice Extractor

A Streamlit app that reads 5 sample billing-invoice emails (all fictional), extracts the key fields and saves them to `log.md`.

## How to run
```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Files
- `app.py`: file extraction code and Streamlit page
- `log.md`: the saved output
- `sample_invoices/`: 5 sample emails, created on the first run

## Screenshots

### 1. App running on localhost
![App home](screenshots/1-app.png)

### 2. Input invoice email
![Input email](screenshots/2-input.png)

### 3. Output saved in log.md
![log.md output](screenshots/3-log.png)

## A bug I found and fixed
- **Bug:** The total showed "Not found" when an invoice said "Grand Total".
- **How I found it:** I changed the label in a sample email and refreshed the app.
- **Fix:** I updated the search pattern in app.py to accept three common labels.
