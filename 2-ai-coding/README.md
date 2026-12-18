# 2-ai-coding: Email Billing Invoice Extractor

A Streamlit app that reads billing-invoice emails (all fictional), extracts the key fields and saves them to `log.md`. It opens with 5 sample invoices already loaded, and you can also upload your own `.eml` or `.txt` invoices from the sidebar.

## Live app
https://invoice-extractor-889.streamlit.app

## Code written by AI
- **Tool used:** Claude
- **My prompt:** Hey, Act as an AI expert:
I need to do an AI coding task!
In which, I have been given a github zip file in which, there is a folder called AI coding in which, there is a readme file!

what we've been asked to do is that there should be app.py and log.md files, in which the app.py file must consist of a file extraction code(it must get 5 sample email billing invoice files) + streamlit code, when the streamlit local host opens, it must get that 5 sample email billing invoice as input and must store the output in the log.md file!
the screenshots of this must be stored in readme.md file!

Kindly help me achieve this in vscode and deploy the localhost in streamlit
- **What I checked:** I ran the app, confirmed all 5 invoices were read correctly, checked that the total billed matches the sum of the invoices, and checked that log.md was updated.

## How it works
1. `app.py` creates 5 sample invoice emails in `sample_invoices/` if they are missing.
2. It reads each email and uses patterns to find the vendor, invoice number, dates, customer and total.
3. The results are shown in the app and saved to `log.md`.

## How to run
Open a terminal in the `2-ai-coding` folder and run:

```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

The app opens at `http://localhost:8501`. Press `Control + C` in the terminal to stop it.

## Files
- `app.py`: file extraction code and Streamlit page
- `log.md`: the saved output
- `requirements.txt`: packages needed
- `sample_invoices/`: 5 sample emails
- `screenshots/`: screenshots of the app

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
