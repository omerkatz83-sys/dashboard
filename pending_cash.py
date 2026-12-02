"""Valuation only: unconverted ILS deposits are not spendable USD."""


def pending_cash_row(cash_state, ils_per_usd):
    amount = round(sum(
        float(item["remaining_ils"])
        for item in cash_state.get("deposits", [])
        if isinstance(item, dict) and item.get("currency") == "ILS"
        and item.get("kind") == "unconverted_cash"
    ), 2)
    if not amount:
        return None
    price = 1 / ils_per_usd
    return {"Ticker": "CASH_ILS", "Name": "מזומן בשקלים (טרם הומר)", "Type": "Cash",
            "Quantity": amount, "Price": price, "Prev Close": price,
            "Value": amount / ils_per_usd, "Value ILS": amount}
