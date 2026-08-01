# SkyPath Flight Search Prototype

A prototype flight connection search engine built with FastAPI and React.

The application allows users to search for flight itineraries between airports, including direct flights and multi-stop connections. The backend loads flight schedule data, applies connection rules, and returns valid itineraries. The frontend provides a responsive search experience and displays available routes.

---

## Start the application

From the project root:

```bash
docker compose up --build
```

This starts:

| Service     | URL                   |
| ----------- | --------------------- |
| Frontend    | http://localhost:5173 |
| Backend API | http://localhost:8000 |

---
## Test the frontend

With the services running, navigate to http://localhost:5173 in your browser

## Test the backend API directly

Example:

```bash
curl "http://localhost:8000/search?origin=JFK&destination=LAX&date=2024-03-15"
```

The API returns available itineraries:

```json
{
  "origin": "JFK",
  "destination": "LAX",
  "date": "2024-03-15",
  "itineraries": []
}
```

---

## Project Structure

```
skypath/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── models/
│   │   ├── services/
│   │   │   ├── flight_data.py
│   │   │   ├── flight_search.py
│   │   │   └── connection_rules.py
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   └── App.jsx
│   ├── Dockerfile
│   └── package.json
│
├── docker-compose.yml
├── flights.json
└── README.md
```

---

# Running the Application

## Prerequisites

You need:

* Docker
* Docker Compose


## Running Tests

Backend tests:

```bash
docker compose exec backend pytest
```

---

# Architecture Decisions

## Backend

The backend is separated into several responsibilities.

### FlightDataService

Responsible for:

* Loading the `flights.json` dataset
* Storing airports and flights
* Providing access to flight data

It does not contain search logic.

This keeps data loading separate from business behavior and makes it easier to replace the data source in the future (for example, a database or external flight API).

---

### FlightSearchService

Responsible for finding valid flight paths.

The search implementation uses a breadth-first search (BFS) approach.

The algorithm:

1. Starts with all flights departing from the origin airport.
2. Explores possible connections.
3. Expands paths up to the maximum allowed number of stops.
4. Validates each connection against the connection rules.
5. Produces complete itineraries.

BFS was chosen because the problem is naturally a graph traversal problem:

* Airports are nodes.
* Flights are directed edges.
* Connections are paths through the graph.

The dataset is relatively small (~260 flights), so BFS provides a simple and reliable solution without requiring more complex graph optimization.

---

### Connection Rules Service

Connection validation is isolated from the search algorithm.

Rules include:

* Minimum domestic layover: 45 minutes
* Minimum international layover: 90 minutes
* Maximum layover: 6 hours
* No airport changes during connections

Separating these rules makes them easier to modify as business requirements evolve.

---

### Time Zone Handling

Flight times in the dataset are local airport times.

The application converts local timestamps using airport timezone information before calculating:

* flight duration
* layover duration
* total itinerary duration

This prevents incorrect calculations across time zones.

Example:

A flight arriving in New York and connecting to a flight departing from London cannot simply compare local clock times because the airports are in different time zones.

---

# Frontend Architecture

The frontend is built using React.

Components are separated by responsibility:

## SearchForm

Responsible for:

* Collecting user input
* Validating airport codes
* Validating required fields
* Sending search requests

It does not manage API responses.

---

## API Client

The API layer isolates backend communication.

Instead of components directly calling:

```javascript
fetch(...)
```

they call:

```javascript
searchFlights(...)
```

This keeps UI components focused on presentation and makes backend changes easier.

---

## SearchResults

Responsible for:

* Empty state handling
* Rendering result lists

---

## ItineraryCard

Responsible for displaying a single itinerary:

* Flight segments
* Layovers
* Total duration
* Price

---

# Tradeoffs Considered

## BFS vs More Advanced Routing Algorithms

A more advanced implementation could use:

* Dijkstra's algorithm
* A*
* Weighted graph search

However, the current requirements only require:

* Maximum two stops
* A relatively small dataset

BFS provides:

* Simple implementation
* Predictable behavior
* Easy debugging

For a production-scale flight search engine with millions of flights, a different approach would likely be required.

---

## In-memory Data vs Database

The application loads flights into memory on startup.

Advantages:

* Simple
* Fast lookups
* Appropriate for a prototype

Tradeoff:

* Data changes require restarting the service
* Not suitable for large datasets

A production system would likely use:

* PostgreSQL
* Redis caching
* A dedicated flight availability service

---

## Frontend State Management

The application currently uses React state.

This is sufficient because:

* Search state is local
* There are few components
* There is no complex global state

A larger application might introduce:

* React Query for server state
* Redux/Zustand for shared application state

---

# Improvements With More Time

## Backend Improvements

### Better Search Optimization

Possible improvements:

* Pre-index flights by origin and date
* Cache common searches
* Add database-backed flight storage
* Use more advanced route optimization algorithms

---

### Additional Search Features

Potential additions:

* Airline filtering
* Price sorting
* Departure time filtering
* Maximum number of connections preference
* Flexible dates
* Round-trip search

---

### Better Error Handling

Could add:

* Structured API error responses
* Request validation models
* Logging and monitoring
* Metrics around search performance

---

## Frontend Improvements

### Better Airport Selection

Replace text inputs with:

* Airport autocomplete
* Airport names and cities
* Recent searches

---

### Improved UX

Add:

* Loading spinner
* Better empty states
* Saved searches
* Mobile-first refinements
* Accessibility improvements

---

### Production Deployment

Would add:

* Environment-specific configuration
* CI/CD pipeline
* Automated tests
* Container image optimization
* HTTPS deployment

---

# Summary

SkyPath demonstrates a complete prototype flight search workflow:

* React frontend
* FastAPI backend
* Docker-based development environment
* Graph-based flight search
* Connection validation
* Time zone-aware itinerary calculation

The architecture intentionally favors simplicity and maintainability while leaving clear paths for scaling into a production system.
