def match_invoice(invoice_cents: int, payment_cents: int, tolerance_cents: int = 0) -> bool:
    return abs(invoice_cents - payment_cents) <= tolerance_cents


def test_exact_and_tolerance_match() -> None:
    assert match_invoice(10000, 10000) is True
    assert match_invoice(10000, 10002, tolerance_cents=5) is True
    assert match_invoice(10000, 10500, tolerance_cents=5) is False
