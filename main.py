from inventory.store import (
    add_product,
    display_products,
    remove_product,
    sales_history,
    sales_report,
    search_product,
    sell_products,
    show_low_stock,
    sort_products,
    update_stock,
)


def read_number(message: str, minimum: int = 0) -> int:
    """Read and validate a numeric input."""

    while True:
        value = input(message).strip()

        if not value.isdigit():
            print("Please enter a valid whole number.")
            continue

        number = int(value)

        if number < minimum:
            print(f"Number must be at least {minimum}.")
            continue

        return number


def add_product_menu():
    """Collect product information from the user."""

    print("\nADD NEW PRODUCT")

    name = input("Product name: ")
    category = input("Product category: ")

    price = read_number("Product price: ", 1)
    stock = read_number("Initial stock: ", 0)

    add_product(name, category, price, stock)


def update_stock_menu():
    """Collect information for stock updates."""

    product_id = input("Enter product ID: ").strip()

    quantity = read_number("Enter new stock quantity: ", 0)

    update_stock(product_id, quantity)


def sorting_menu():
    """Display available sorting options."""

    print("\nSORT PRODUCTS")
    print("1. Sort by name")
    print("2. Sort by price")
    print("3. Sort by stock")

    choice = input("Choose an option: ").strip()

    sort_products(choice)


def inventory_menu():
    """Display the inventory management menu."""

    while True:
        print("\n===== INVENTORY MANAGEMENT =====")
        print("1. Display all products")
        print("2. Add a new product")
        print("3. Search for a product")
        print("4. Remove a product")
        print("5. Update product stock")
        print("6. Sort products")
        print("7. Show low-stock products")
        print("0. Return to main menu")

        choice = input("Choose an option: ").strip()

        match choice:
            case "1":
                display_products()

            case "2":
                add_product_menu()

            case "3":
                keyword = input("Enter search keyword: ")
                search_product(keyword)

            case "4":
                product_id = input("Enter product ID: ").strip()
                remove_product(product_id)

            case "5":
                update_stock_menu()

            case "6":
                sorting_menu()

            case "7":
                threshold = read_number(
                    "Enter low-stock threshold: ", 0
                )
                show_low_stock(threshold)

            case "0":
                break

            case _:
                print("Invalid option. Try again.")


def sales_menu():
    """Display the sales management menu."""

    while True:
        print("\n===== SALES MANAGEMENT =====")
        print("1. Create a new sale")
        print("2. View sales report")
        print("3. View sales history")
        print("0. Return to main menu")

        choice = input("Choose an option: ").strip()

        match choice:
            case "1":
                sell_products()

            case "2":
                sales_report()

            case "3":
                sales_history()

            case "0":
                break

            case _:
                print("Invalid option. Try again.")


def main():
    """Run the main application."""

    while True:
        print("\n" + "=" * 45)
        print("     SMART INVENTORY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Inventory Management")
        print("2. Sales Management")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        match choice:
            case "1":
                inventory_menu()

            case "2":
                sales_menu()

            case "0":
                print("\nThank you for using the system.")
                break

            case _:
                print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
