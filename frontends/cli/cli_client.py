import requests
import sys
from typing import Optional

API_BASE = 'http://localhost:5000/api'
GATEWAY = 'http://localhost:5000'


class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'


def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'=' * 60}")
    print(f"{text:^60}")
    print(f"{'=' * 60}{Colors.ENDC}\n")


def print_success(text):
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")


def print_error(text):
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")


def print_info(text):
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")


def check_health():
    print_header("SYSTEM HEALTH CHECK")
    try:
        response = requests.get(f"{GATEWAY}/health", timeout=2)
        data = response.json()

        print(f"Gateway: {Colors.OKGREEN if data['gateway'] == 'healthy' else Colors.FAIL}{data['gateway']}{Colors.ENDC}")
        print("\nServices:")
        for service, status in data['services'].items():
            status_text = status.get('status', 'unknown')
            color = Colors.OKGREEN if status_text == 'healthy' else Colors.FAIL
            print(f"  {service}: {color}{status_text}{Colors.ENDC}")
    except Exception as e:
        print_error(f"Failed to check health: {e}")


def list_users():
    print_header("USERS")
    try:
        response = requests.get(f"{API_BASE}/users/users")
        users = response.json()

        print(f"{'ID':<5} {'Name':<20} {'Email':<30} {'Role':<10}")
        print("-" * 65)
        for user in users:
            print(f"{user['id']:<5} {user['name']:<20} {user['email']:<30} {user['role']:<10}")
        print(f"\n{Colors.OKGREEN}Total: {len(users)} users{Colors.ENDC}")
    except Exception as e:
        print_error(f"Failed to fetch users: {e}")


def list_products():
    print_header("PRODUCTS")
    try:
        response = requests.get(f"{API_BASE}/products/products")
        products = response.json()

        print(f"{'ID':<5} {'Name':<20} {'Price':<10} {'Stock':<10}")
        print("-" * 45)
        for product in products:
            print(f"{product['id']:<5} {product['name']:<20} ${product['price']:<9.2f} {product['stock']:<10}")
        print(f"\n{Colors.OKGREEN}Total: {len(products)} products{Colors.ENDC}")
    except Exception as e:
        print_error(f"Failed to fetch products: {e}")


def list_orders():
    print_header("ORDERS")
    try:
        response = requests.get(f"{API_BASE}/orders/orders")
        orders = response.json()

        print(f"{'ID':<5} {'User ID':<10} {'Product ID':<12} {'Qty':<6} {'Total':<12} {'Status':<15}")
        print("-" * 70)
        for order in orders:
            status_color = {
                'pending': Colors.WARNING,
                'processing': Colors.OKBLUE,
                'completed': Colors.OKGREEN,
                'cancelled': Colors.FAIL
            }.get(order['status'], '')

            print(f"{order['id']:<5} {order['user_id']:<10} {order['product_id']:<12} "
                  f"{order['quantity']:<6} ${order['total']:<11.2f} "
                  f"{status_color}{order['status']:<15}{Colors.ENDC}")
        print(f"\n{Colors.OKGREEN}Total: {len(orders)} orders{Colors.ENDC}")
    except Exception as e:
        print_error(f"Failed to fetch orders: {e}")


def create_order():
    print_header("CREATE NEW ORDER")
    try:
        user_id = int(input("Enter User ID: "))
        product_id = int(input("Enter Product ID: "))
        quantity = int(input("Enter Quantity: "))

        product_response = requests.get(f"{API_BASE}/products/products/{product_id}")
        if product_response.status_code != 200:
            print_error("Product not found")
            return

        product = product_response.json()
        total = product['price'] * quantity

        order_data = {
            "user_id": user_id,
            "product_id": product_id,
            "quantity": quantity,
            "total": total
        }

        response = requests.post(f"{API_BASE}/orders/orders", json=order_data)
        if response.status_code == 201:
            order = response.json()
            print_success(f"Order created successfully! Order ID: {order['id']}")
            print_info(f"Total: ${total:.2f}")
        else:
            print_error("Failed to create order")
    except ValueError:
        print_error("Invalid input. Please enter numbers only.")
    except Exception as e:
        print_error(f"Failed to create order: {e}")


def show_menu():
    print_header("MICROSERVICES CLI CLIENT")
    print("1. Check System Health")
    print("2. List Users")
    print("3. List Products")
    print("4. List Orders")
    print("5. Create Order")
    print("0. Exit")
    print()


def main():
    while True:
        show_menu()
        choice = input(f"{Colors.BOLD}Enter your choice: {Colors.ENDC}").strip()

        if choice == '1':
            check_health()
        elif choice == '2':
            list_users()
        elif choice == '3':
            list_products()
        elif choice == '4':
            list_orders()
        elif choice == '5':
            create_order()
        elif choice == '0':
            print_info("Goodbye!")
            sys.exit(0)
        else:
            print_error("Invalid choice. Please try again.")

        input(f"\n{Colors.BOLD}Press Enter to continue...{Colors.ENDC}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}Interrupted by user{Colors.ENDC}")
        sys.exit(0)
