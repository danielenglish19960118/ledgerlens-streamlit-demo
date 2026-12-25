import streamlit as st
from ledgerlens_core import check_invoice, find_duplicates
st.set_page_config(page_title="LedgerLens Invoice Check", page_icon="🧾")
st.title("LedgerLens — Invoice Check Demo")
st.caption("Free demo by Chenghan Yang (DanielVerse), Taiwan. Synthetic data only; nothing is stored.")
subtotal = st.number_input("Subtotal", min_value=0.0, value=1000.0, step=10.0)
tax_rate = st.number_input("Tax rate (0.05 = 5%)", min_value=0.0, max_value=1.0, value=0.05, step=0.01)
total = st.number_input("Invoice total", min_value=0.0, value=1050.0, step=10.0)
number = st.text_input("Invoice number", value="INV-2026-001")
vendor = st.text_input("Vendor", value="Example Supplier")
if st.button("Check invoice"):
    r = check_invoice(subtotal, tax_rate, total, number, vendor)
    if r["ok"]:
        st.success(r["verdict"])
    else:
        st.warning(r["verdict"])
    st.json(r)
st.subheader("Duplicate check")
raw = st.text_area("One per line: vendor,invoice_number", value="Example Supplier,INV-1\nExample Supplier,INV-1")
if st.button("Find duplicates"):
    rows = [{"vendor": a.strip(), "invoice_number": b.strip()} for line in raw.splitlines() if "," in line for a, b in [line.split(",", 1)]]
    st.write(find_duplicates(rows) or "No duplicates found.")
