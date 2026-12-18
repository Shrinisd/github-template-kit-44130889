"""Reads billing-invoice emails, extracts key fields and saves them to log.md."""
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


def to_number(text):
    """Turn 'INR 2,499.00' into 2499.0 (0.0 if there is no number)."""
    match = re.search(r"\d[\d,]*(?:\.\d+)?", text)
    return float(match.group().replace(",", "")) if match else 0.0


def write_log(records, source):
    """Save the extracted data to log.md as a Markdown table."""
    headers = list(records[0])
    lines = [
        "# Invoice Extraction Log",
        "",
        f"Last run: {datetime.now():%Y-%m-%d %H:%M:%S}  ",
        f"Source: {source}  ",
        f"Files processed: {len(records)}",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "---|" * len(headers),
    ]
    for record in records:
        cells = [str(record[h]).replace("|", "\\|") for h in headers]
        lines.append("| " + " | ".join(cells) + " |")
    LOG_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


st.set_page_config(page_title="Invoice Extractor", page_icon="🧾", layout="wide")
st.markdown(
    """
    <style>
    h1 { color: #3B82C4; }
    [data-testid="stMetric"] {
        background: rgba(59, 130, 196, 0.10);
        border-radius: 8px;
        padding: 12px 16px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Email Billing Invoice Extractor")
st.write("Reads billing-invoice emails, pulls out the key details and saves them to `log.md`.")

create_samples()

with st.sidebar:
    st.header("Choose invoices")
    uploaded = st.file_uploader(
        "Upload invoice emails (.eml or .txt)", type=["eml", "txt"], accept_multiple_files=True
    )
    st.caption("Upload nothing to use the 5 sample invoices.")

if uploaded:
    inputs = [(f.name, f.getvalue()) for f in uploaded]
    source = "uploaded files"
else:
    inputs = [(p.name, p.read_bytes()) for p in sorted(SAMPLE_DIR.glob("*.eml"))]
    source = "sample_invoices/"

results = [extract_invoice(name, raw) for name, raw in inputs]
records = [record for record, _ in results]

col1, col2, col3 = st.columns(3)
col1.metric("Invoices processed", len(records))
col2.metric("Vendors", len({r["Vendor"] for r in records}))
col3.metric("Total billed", f"{sum(to_number(r['Total Amount']) for r in records):,.2f}")

try:
    write_log(records, source)
    st.success(f"Output saved to log.md (source: {source})")
except OSError:
    st.warning("Could not write log.md in this environment.")

tab_data, tab_emails, tab_log = st.tabs(["Extracted data", "Input emails", "log.md"])

with tab_data:
    st.dataframe(pd.DataFrame(records), hide_index=True)

with tab_emails:
    for record, body in results:
        with st.expander(f"{record['File']} - {record['Vendor']}"):
            st.text(body)

with tab_log:
    if LOG_FILE.exists():
        st.code(LOG_FILE.read_text(encoding="utf-8"), language="markdown")
