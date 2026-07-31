# Fuel Optimizer 🚗⛽

A Django REST API that integrates with OpenRouteService to calculate driving routes, estimate fuel stops, and compute total travel costs.

## Features
- Route calculation using OpenRouteService
- Fuel stop optimization logic
- JSON-based API endpoints
- Easy integration with Postman for testing

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/fuel_optimizer.git
   cd fuel_optimizer
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # Windows Git Bash
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add your API key to `.env`:
   ```
   ORS_API_KEY=your_openrouteservice_api_key
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Start the server:
   ```bash
   python manage.py runserver
   ```

## Usage
Send a POST request to:
```
http://127.0.0.1:8000/api/optimize-route/
```

With JSON body:
```json
{
  "start": [-122.4194, 37.7749],
  "end": [-118.2437, 34.0522]
}
```

## License
MIT License
