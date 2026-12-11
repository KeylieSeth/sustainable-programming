"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

EXTRA_PROSCIUTTO_BUFALA = 25
EXTRA_INGREDIENTS = 10

DISCOUNT_PERCENTAGE = 0.1

FREE_DELIVERY_FROM = 300
DELIVERY_FEE = 49

VAT_RATE = 0.12

MENU = {
    "margherita": 85,
    "vesuvio": 95,
    "funghi": 95,
    "capricciosa": 105,
    "quattro stagioni": 115,
}

SIZE_FACTORS = {"small": 0.8, "family": 2}


def line(text, amount):
    """Return a line of the receipt: the text, then the amount, right-aligned."""
    return text.ljust(28) + f"{amount:8.2f}"


def price_for_extras(extras, size):
    extras_price = 0

    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            extras_price += EXTRA_PROSCIUTTO_BUFALA
        else:
            extras_price += EXTRA_INGREDIENTS

    if size == "family":
        extras_price = extras_price * 2

    return extras_price


def calculate_discount(student, subtotal):
    discount = 0

    if student and subtotal > 0:
        discount = subtotal * DISCOUNT_PERCENTAGE

    return discount


def calculate_delivery_fee(total):

    delivery_cost = 0 if total >= FREE_DELIVERY_FROM else DELIVERY_FEE

    return delivery_cost


def calculate_vat(total):
    return total - total / (1 + VAT_RATE)


def format_pizza_receipt_lines(size, pizza, pizza_price, extras):
    pizza_line = []
    pizza_line.append(line(size.capitalize() + " " + pizza, pizza_price))

    if len(extras) > 0:
        pizza_line.append("  + " + ", ".join(extras))

    return pizza_line


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0

    for pizza, size, extras in order:
        pizza_price = price_for_one_pizza(pizza, size)
        extras_price = price_for_extras(extras, size)
        total_pizza_price = pizza_price + extras_price

        receipt_lines.extend(format_pizza_receipt_lines(size, pizza, total_pizza_price, extras))

        subtotal += pizza_price + extras_price

    receipt_lines.append("-" * 36)
    receipt_lines.append(line("Subtotal", subtotal))

    # 10 % off for students
    discount_sum = calculate_discount(student, subtotal)

    if discount_sum != 0:
        receipt_lines.append(line("Student discount", -discount_sum))

    total = subtotal - discount_sum

    if delivery:
        delivery_price = calculate_delivery_fee(total)

        total += delivery_price

        if delivery_price == 0:
            receipt_lines.append(line("Delivery", 0))
        else:
            receipt_lines.append(line("Delivery", DELIVERY_FEE))

    receipt_lines.append("=" * 36)
    receipt_lines.append(line("Total", total))
    receipt_lines.append(line("of which VAT", calculate_vat(total)))
    return "\n".join(receipt_lines)


def price_for_one_pizza(pizza, size):
    """Return the price of a pizza."""
    pizza_price = MENU.get(pizza)

    if pizza_price is None:
        raise ValueError("No such pizza: " + pizza)

    size_factor = SIZE_FACTORS.get(size, 1)
    pizza_price = pizza_price * size_factor

    return pizza_price
