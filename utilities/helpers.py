from functools import wraps


def operation_log(func):
    """Decorator that displays a message after a successful operation."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        if result:
            print(f"\nOperation completed: {func.__name__}")

        return result

    return wrapper


def generate_low_stock(products, threshold=5):
    """Generator that yields products with low stock."""

    for product_id, product in products.items():
        if product["stock"] <= threshold:
            yield product_id, product


def format_money(amount):
    """Format an amount with thousands separators."""

    return f"{amount:,}"


def calculate_total(items):
    """Calculate the total value of a shopping cart."""

    total = 0

    for item in items:
        total += item[2]

    return total
