# Microservices Demo

A demonstration of microservices architecture with Python Flask, featuring multiple backend services, an API gateway, and two different frontend clients.

## Architecture

```
┌─────────────────┐         ┌─────────────────┐
│   Web Frontend  │         │   CLI Client    │
│   (HTML/JS)     │         │   (Python)      │
└────────┬────────┘         └────────┬────────┘
         │                           │
         └───────────┬───────────────┘
                     │
              ┌──────▼──────┐
              │ API Gateway │
              │   :5000     │
              └──────┬──────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
    ┌────▼───┐  ┌───▼────┐  ┌───▼────┐
    │ User   │  │Product │  │ Order  │
    │Service │  │Service │  │Service │
    │ :5001  │  │ :5002  │  │ :5003  │
    └────────┘  └────────┘  └────────┘
```

## Services

### Backend Microservices

1. **User Service** (Port 5001)
   - Manages user data
   - Endpoints: `/users`, `/users/<id>`

2. **Product Service** (Port 5002)
   - Manages product catalog
   - Endpoints: `/products`, `/products/<id>`, `/products/<id>/stock`

3. **Order Service** (Port 5003)
   - Manages orders
   - Endpoints: `/orders`, `/orders/<id>`, `/orders/<id>/status`

### API Gateway (Port 5000)

- Central entry point for all API requests
- Routes requests to appropriate microservices
- Health check endpoint: `/health`
- API proxy: `/api/<service>/<path>`

### Frontends

1. **Web Frontend**
   - Modern, responsive dashboard
   - Real-time data updates every 5 seconds
   - System health monitoring
   - Access at: http://localhost:5000

2. **CLI Client**
   - Interactive command-line interface
   - Color-coded output
   - Menu-driven navigation
   - Full CRUD operations

## Setup and Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

You need to run all services in separate terminal windows:

### Terminal 1 - User Service
```bash
python services/user_service.py
```

### Terminal 2 - Product Service
```bash
python services/product_service.py
```

### Terminal 3 - Order Service
```bash
python services/order_service.py
```

### Terminal 4 - API Gateway
```bash
python gateway/api_gateway.py
```

### Terminal 5 - CLI Client (Optional)
```bash
python frontends/cli/cli_client.py
```

## Accessing the Application

### Web Frontend
Open your browser and navigate to:
```
http://localhost:5000
```

The dashboard will show:
- System health status
- All users
- All products
- All orders

### CLI Client
Run the CLI client in a terminal:
```bash
python frontends/cli/cli_client.py
```

Menu options:
1. Check System Health
2. List Users
3. List Products
4. List Orders
5. Create Order
0. Exit

## API Examples

### Direct Service Calls

```bash
# Get all users
curl http://localhost:5001/users

# Get all products
curl http://localhost:5002/products

# Get all orders
curl http://localhost:5003/orders
```

### Through API Gateway

```bash
# Get all users through gateway
curl http://localhost:5000/api/users/users

# Get all products through gateway
curl http://localhost:5000/api/products/products

# Create an order through gateway
curl -X POST http://localhost:5000/api/orders/orders \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "product_id": 1, "quantity": 2, "total": 1999.98}'

# Check system health
curl http://localhost:5000/health
```

## Features

### Implemented Features
- RESTful API design
- Service discovery through API Gateway
- Health monitoring for all services
- CORS enabled for web access
- In-memory data storage
- Multiple frontend options
- Real-time dashboard updates

### Microservices Patterns Demonstrated
- API Gateway pattern
- Service registry (hardcoded URLs)
- Health check endpoints
- Request routing and proxying
- Service isolation

## Project Structure

```
micro_demo/
├── services/
│   ├── user_service.py      # User management service
│   ├── product_service.py   # Product catalog service
│   └── order_service.py     # Order management service
├── gateway/
│   └── api_gateway.py       # API Gateway and router
├── frontends/
│   ├── web/
│   │   └── index.html       # Web dashboard
│   └── cli/
│       └── cli_client.py    # CLI client
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Troubleshooting

### Services not starting
- Ensure ports 5000-5003 are not in use
- Check that all dependencies are installed

### Web frontend not loading
- Verify API Gateway is running on port 5000
- Check browser console for errors

### CLI client connection errors
- Ensure all services and gateway are running
- Check firewall settings

## Future Enhancements

Potential improvements:
- Database integration (PostgreSQL, MongoDB)
- Service discovery (Consul, Eureka)
- Message queue (RabbitMQ, Kafka)
- Containerization with Docker
- Authentication and authorization
- Load balancing
- Circuit breaker pattern
- Distributed tracing
- API rate limiting

## License

This is a demonstration project for educational purposes.
