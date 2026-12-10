"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

EXTRA_PROSCIUTTO_BUFALA = 25
EXTRA_INGREDIENTS = 10

DISCOUNT_PERCENTAGE = 0.1

FREE_DELIVERY_FROM = 300
DELIVERY_FEE = 49

VAT_RATE = 0.12

SMALL_PIZZA_PRICE_FACTOR = 0.8


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0

    for pizza, size, extras in order:
        pizza_price = price_for_one_pizza(pizza, size)
        extras_price = 0
        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extras_price += EXTRA_PROSCIUTTO_BUFALA
            else:
                extras_price += EXTRA_INGREDIENTS
        if size == "family":
            extras_price = extras_price * 2
        receipt_lines.append(
            (size.capitalize() + " " + pizza).ljust(28) + f"{pizza_price + extras_price:8.2f}"
        )
        if len(extras) > 0:
            receipt_lines.append("  + " + ", ".join(extras))
        subtotal += pizza_price + extras_price

    receipt_lines.append("-" * 36)
    receipt_lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    discounted_total = subtotal

    # 10 % off for students
    if student and discounted_total > 0:
        discount = discounted_total * DISCOUNT_PERCENTAGE
        receipt_lines.append("Student discount".ljust(28) + f"{-discount:8.2f}")
        discounted_total -= discount

    total = discounted_total
    if delivery:
        if total >= FREE_DELIVERY_FROM:
            receipt_lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            receipt_lines.append("Delivery".ljust(28) + f"{DELIVERY_FEE:8.2f}")
            total += DELIVERY_FEE
    receipt_lines.append("=" * 36)
    receipt_lines.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_lines.append("of which VAT".ljust(28) + f"{total - total / (1 + VAT_RATE):8.2f}")
    return "\n".join(receipt_lines)


def price_for_one_pizza(pizza, size):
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
        pizza_price = pizza_price * SMALL_PIZZA_PRICE_FACTOR
    elif size == "family":
        pizza_price = pizza_price * 2
    return pizza_price
