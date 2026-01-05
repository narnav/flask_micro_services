"""
Microservices Demo Launcher
This script helps launch all services in the correct order
"""

def print_header(text):
    print("\n" + "=" * 60)
    print(f"{text:^60}")
    print("=" * 60 + "\n")

def main():
    print_header("Microservices Demo Launcher")

    print("This demo requires running multiple services.")
    print("\nPlease open separate terminal windows and run:")
    print("\n1. Terminal 1 - User Service:")
    print("   python services/user_service.py")
    print("\n2. Terminal 2 - Product Service:")
    print("   python services/product_service.py")
    print("\n3. Terminal 3 - Order Service:")
    print("   python services/order_service.py")
    print("\n4. Terminal 4 - API Gateway:")
    print("   python gateway/api_gateway.py")
    print("\n5. Terminal 5 - CLI Client (optional):")
    print("   python frontends/cli/cli_client.py")

    print("\n" + "=" * 60)
    print("\nOnce all services are running:")
    print("- Web UI: http://localhost:5000")
    print("- API Gateway: http://localhost:5000/health")
    print("\n" + "=" * 60)

if __name__ == '__main__':
    main()
