from decimal import Decimal, ROUND_HALF_UP


def D(x):
    return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def check_invoice(subtotal, tax_rate, total, invoice_number="", vendor=""):
    sub, rate, tot = D(subtotal), Decimal(str(tax_rate)), D(total)
    expected_tax = D(sub * rate)
    expected_total = D(sub + expected_tax)
    diff = D(tot - expected_total)
    issues = []
    if diff != 0:
        issues.append(f"total mismatch: expected {expected_total}, got {tot}, difference {diff:+}")
    if not invoice_number:
        issues.append("missing invoice_number")
    if not vendor:
        issues.append("missing vendor")
    return {"ok": not issues, "expected_tax": str(expected_tax), "expected_total": str(expected_total), "difference": str(diff), "issues": issues, "verdict": "ready" if not issues else "needs clarification"}


def find_duplicates(invoices):
    seen, dup = {}, []
    for inv in invoices:
        key = (inv.get("vendor", ""), inv.get("invoice_number", ""))
        if key in seen and key[1]:
            dup.append(key[1])
        seen[key] = True
    return sorted(set(dup))
