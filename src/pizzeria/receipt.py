"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0
    # order is a list of (pizza, size, extras)
    for order_item in order:
        pizza_price = price(order_item[0], order_item[1])
        extras_price = 0
        for extra in order_item[2]:
            if extra == "prosciutto" or extra == "bufala":
                extras_price += 25
            else:
                extras_price += 10
        if order_item[1] == "family":
            extras_price = extras_price * 2
        receipt_lines.append(
            (order_item[1].capitalize() + " " + order_item[0]).ljust(28)
            + f"{pizza_price + extras_price:8.2f}"
        )
        if len(order_item[2]) > 0:
            receipt_lines.append("  + " + ", ".join(order_item[2]))
        subtotal += pizza_price + extras_price

    receipt_lines.append("-" * 36)
    receipt_lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    # 10 % off for students and seniors
    discounted_total = subtotal
    if student and discounted_total > 0:
        discount = discounted_total * 0.1
        receipt_lines.append("Student discount".ljust(28) + f"{-discount:8.2f}")
        discounted_total -= discount

    total = discounted_total
    if delivery:
        if total >= 300:
            receipt_lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            receipt_lines.append("Delivery".ljust(28) + f"{49:8.2f}")
            total += 49
    receipt_lines.append("=" * 36)
    receipt_lines.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_lines.append("of which VAT".ljust(28) + f"{total - total / 1.12:8.2f}")
    return "\n".join(receipt_lines)


def price(pizza, size):
    """Return the price of a pizza."""
    if pizza == "margherita":
        pizza_price = 85
    elif pizza == "vesuvio" or pizza == "funghi":
        pizza_price = 95
    elif pizza == "capricciosa":
        pizza_price = 105
    elif pizza == "quattro stagioni":
        pizza_price = 115
    else:
        raise ValueError("No such pizza: " + pizza)
    if size == "small":
        pizza_price = price * 0.8
    elif size == "family":
        pizza_price = price * 2
    # x = x * 1.25 for the big one, if we get bigger boxes
    return pizza_price
