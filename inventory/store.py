from utilities.helpers import calculate_total, generate_low_stock, operation_log

# Main inventory database
products = {}

# Sales history
sales = []

# Automatic product ID counter
next_product_id = 1001


@operation_log
def add_product(name: str, category: str, price: int, stock: int) -> bool:
    """Add a new product to the inventory."""

    global next_product_id

    name = name.strip().capitalize()
    category = category.strip().capitalize()

    if not name or not category:
        print("Name and category cannot be empty.")
        return False

    if price <= 0 or stock < 0:
        print("Invalid price or stock quantity.")
        return False

    # Check for duplicate product names
    for product in products.values():
        if product["name"].lower() == name.lower():
            print("This product already exists.")
            return False

    product_id = str(next_product_id)

    products[product_id] = {
        "name": name,
        "category": category,
        "price": price,
        "stock": stock,
    }

    next_product_id += 1

    print(f"Product added successfully. ID: {product_id}")

    return True


def display_products():
    """Display all available products."""

    if not products:
        print("Inventory is empty.")
        return

    print("\n" + "=" * 65)
    print("INVENTORY")
    print("=" * 65)

    print(
        f"{'ID':<10}"
        f"{'NAME':<20}"
        f"{'CATEGORY':<15}"
        f"{'PRICE':<10}"
        f"{'STOCK'}"
    )

    print("-" * 65)

    for product_id, product in products.items():
        print(
            f"{product_id:<10}"
            f"{product['name']:<20}"
            f"{product['category']:<15}"
            f"{product['price']:<10,}"
            f"{product['stock']}"
        )

    print("=" * 65)


@operation_log
def search_product(keyword: str) -> bool:
    """Search products by name or category."""

    keyword = keyword.strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return False

    found = False

    for product_id, product in products.items():
        if (
            keyword in product["name"].lower()
            or keyword in product["category"].lower()
        ):
            print(
                product_id,
                product["name"],
                product["category"],
                product["price"],
                product["stock"],
            )

            found = True

    if not found:
        print("No matching products found.")

    return found


@operation_log
def remove_product(product_id: str) -> bool:
    """Remove a product from the inventory."""

    if product_id not in products:
        print("Product ID not found.")
        return False

    removed_product = products.pop(product_id)

    print(f"{removed_product['name']} was removed.")

    return True


@operation_log
def update_stock(product_id: str, quantity: int) -> bool:
    """Update the stock quantity of a product."""

    if product_id not in products:
        print("Product ID not found.")
        return False

    if quantity < 0:
        print("Quantity cannot be negative.")
        return False

    products[product_id]["stock"] = quantity

    print("Stock updated successfully.")

    return True


def sort_products(sort_option: str):
    """Sort products using callback functions."""

    if not products:
        print("Inventory is empty.")
        return

    sort_callbacks = {
        "1": lambda item: item[1]["name"],
        "2": lambda item: item[1]["price"],
        "3": lambda item: item[1]["stock"],
    }

    if sort_option not in sort_callbacks:
        print("Invalid sorting option.")
        return

    sorted_products = sorted(
        products.items(),
        key=sort_callbacks[sort_option],
    )

    for product_id, product in sorted_products:
        print(
            product_id,
            product["name"],
            product["price"],
            product["stock"],
        )


def show_low_stock(threshold: int = 5) -> bool:
    """Display products with low stock using a generator."""

    found = False

    print("\nLOW STOCK PRODUCTS")
    print("-" * 40)

    for product_id, product in generate_low_stock(products, threshold):
        print(
            f"{product_id} | "
            f"{product['name']} | "
            f"Stock: {product['stock']}"
        )

        found = True

    if not found:
        print("No low-stock products found.")

    return found


@operation_log
def sell_products() -> bool:
    """Create a shopping cart and complete a sale."""

    if not products:
        print("No products available for sale.")
        return False

    cart = []

    while True:
        display_products()

        product_id = input(
            "\nEnter product ID (or 'done' to finish): "
        ).strip()

        if product_id.lower() == "done":
            break

        if product_id not in products:
            print("Invalid product ID.")
            continue

        product = products[product_id]

        # Calculate already reserved quantity in the cart
        reserved_quantity = sum(
            item[1] for item in cart
            if item[0] == product_id
        )

        available_stock = product["stock"] - reserved_quantity

        quantity_input = input("Enter quantity: ").strip()

        if not quantity_input.isdigit():
            print("Quantity must be a positive number.")
            continue

        quantity = int(quantity_input)

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        if quantity > available_stock:
            print("Not enough stock available.")
            continue

        subtotal = product["price"] * quantity

        cart.append([
            product_id,
            quantity,
            subtotal,
        ])

        print(f"{product['name']} added to cart.")

    if not cart:
        print("Shopping cart is empty.")
        return False

    total = calculate_total(cart)

    print("\nSHOPPING CART")
    print("-" * 40)

    for item in cart:
        product = products[item[0]]

        print(
            f"{product['name']} | "
            f"Quantity: {item[1]} | "
            f"Subtotal: {item[2]:,}"
        )

    print("-" * 40)
    print(f"TOTAL: {total:,}")

    confirmation = input(
        "\nConfirm sale? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("Sale cancelled.")
        return False

    # Update inventory after successful confirmation
    for item in cart:
        product_id = item[0]
        quantity = item[1]

        products[product_id]["stock"] -= quantity

    sale_record = {
        "items": cart.copy(),
        "total": total,
    }

    sales.append(sale_record)

    print("Sale completed successfully.")

    return True


def sales_report():
    """Generate a sales summary."""

    if not sales:
        print("No sales have been recorded.")
        return

    total_revenue = 0
    total_transactions = len(sales)
    total_items_sold = 0

    for sale in sales:
        total_revenue += sale["total"]

        for item in sale["items"]:
            total_items_sold += item[1]

    average_sale = total_revenue / total_transactions

    print("\nSALES REPORT")
    print("=" * 40)

    print(f"Total transactions: {total_transactions}")
    print(f"Items sold: {total_items_sold}")
    print(f"Total revenue: {total_revenue:,}")
    print(f"Average sale: {average_sale:,.2f}")

    print("=" * 40)


def sales_history():
    """Display all recorded sales."""

    if not sales:
        print("No sales history available.")
        return

    for index, sale in enumerate(sales, start=1):
        print(
            f"Sale #{index} | "
            f"Total: {sale['total']:,}"
        )

        for item in sale["items"]:
            product_id = item[0]
            quantity = item[1]

            print(
                f"  Product ID: {product_id} | "
                f"Quantity: {quantity}"
            )
