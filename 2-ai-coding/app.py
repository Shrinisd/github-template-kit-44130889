"""Reads 5 sample billing-invoice emails, extracts key fields and saves them to log.md."""
import re
from datetime import datetime
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import parseaddr
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
SAMPLE_DIR = BASE_DIR / "sample_invoices"
LOG_FILE = BASE_DIR / "log.md"

# vendor, sender, invoice number, invoice date, due date, customer, total (all fictional)
SAMPLES = [
    ("CloudNest Hosting", "billing@cloudnest.example", "CN-1001", "2026-11-02", "2026-11-17", "Asha Traders", 2499.00),
    ("BrightNet Broadband", "accounts@brightnet.example", "BN-5520", "2026-11-05", "2026-11-20", "Ravi Kumar", 1179.00),
    ("PaperTrail Supplies", "invoices@papertrail.example", "PT-0347", "2026-11-10", "2026-11-25", "Meera Designs", 8640.50),
    ("SwiftShip Couriers", "finance@swiftship.example", "SS-7781", "2026-11-14", "2026-11-29", "Kiran Stores", 3215.75),
    ("PixelSoft Licences", "sales@pixelsoft.example", "PS-2090", "2026-11-21", "2026-12-06", "Nila Studio", 15999.00),
]

# The text to search for, for each field taken from the email body
PATTERNS = {
    "Invoice Number": r"^Invoice Number\s*:\s*(.+)$",
    "Invoice Date": r"^Invoice Date\s*:\s*(.+)$",
    "Due Date": r"^Due Date\s*:\s*(.+)$",
    "Bill To": r"^Bill To\s*:\s*(.+)$",
    "Total Amount": r"^(?:Total Amount Due|Grand Total|Amount Payable)\s*:\s*(.+)$",
}


def create_samples():
    """Create the 5 sample .eml files if they do not exist yet."""
    SAMPLE_DIR.mkdir(exist_ok=True)
    for i, (vendor, sender, number, date, due, customer, total) in enumerate(SAMPLES, 1):
        path = SAMPLE_DIR / f"invoice_{i}.eml"
        if path.exists():
            continue
        msg = EmailMessage()
        msg["From"] = f"{vendor} <{sender}>"
        msg["To"] = "accounts@customer.example"
        msg["Subject"] = f"Invoice {number} from {vendor}"
        msg.set_content(
            f"Dear {customer},\n\n"
            f"Here are your billing details.\n\n"
            f"Invoice Number: {number}\n"
            f"Invoice Date: {date}\n"
            f"Due Date: {due}\n"
            f"Bill To: {customer}\n"
            f"Total Amount Due: INR {total:,.2f}\n\n"
            f"Thank you,\n{vendor}\n"
        )
        path.write_bytes(bytes(msg))


def extract_invoice(filename, raw):
    """Return the invoice fields found in one email file, plus its body text."""
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    part = msg.get_body(preferencelist=("plain",))
    body = part.get_content() if part else ""
    body = body.replace("\r\n", "\n")

    sender_name, sender_email = parseaddr(str(msg.get("From", "")))
    record = {"File": filename, "Vendor": sender_name or sender_email or "Not found"}
    for field, pattern in PATTERNS.items():
        match = re.search(pattern, body, re.IGNORECASE | re.MULTILINE)
        record[field] = match.group(1).strip() if match else "Not found"
    return record, body


def write_log(records):
    """Save the extracted data to log.md as a Markdown table."""
    headers = list(records[0])
    lines = [
        "# Invoice Extraction Log",
        "",
        f"Last run: {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Files processed: {len(records)}",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "---|" * len(headers),
    ]
    for record in records:
        cells = [str(record[h]).replace("|", "\\|") for h in headers]
        lines.append("| " + " | ".join(cells) + " |")
    LOG_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


st.set_page_config(page_title="Invoice Extractor", layout="wide")
st.title("Email Billing Invoice Extractor")

create_samples()
files = sorted(SAMPLE_DIR.glob("*.eml"))
st.write(f"Loaded **{len(files)}** invoice emails from `sample_invoices/`.")

results = [extract_invoice(f.name, f.read_bytes()) for f in files]
records = [record for record, _ in results]

st.subheader("Extracted data")
st.dataframe(pd.DataFrame(records), hide_index=True)

write_log(records)
st.success("Output saved to log.md")

st.subheader("Input emails")
for record, body in results:
    with st.expander(f"{record['File']} - {record['Vendor']}"):
        st.text(body)

st.subheader("log.md")
st.code(LOG_FILE.read_text(encoding="utf-8"), language="markdown")
