# SFWE415 Term Project — Multi-Language E-Commerce Platform

Team project implementing a small e-commerce platform with independently deployable services.

## MVP demo

1. User registers and signs in.
2. User browses and searches products.
3. User adds products to a client-side cart.
4. User places an order; the order service checks availability and records it.
5. User views order history.

Payments are simulated for the MVP. Inventory belongs to Product Service; a separate Inventory Service is outside initial scope.

## Planned components

| Component | Technology | Responsibility |
|---|---|---|
| User Service | Node.js, Express, MongoDB | Accounts, profiles, JWT authentication |
| Product Service | Python, FastAPI, PostgreSQL | Catalog, categories, stock, search API |
| Order Service | Java, Spring Boot, MySQL | Orders, history, simulated payment |
| API Gateway | TypeScript, Express | Routing, JWT verification, request logging |
| Frontend | JavaScript, React | Store UI and client-side cart |

Elasticsearch, a message broker, service discovery, and cloud deployment are stretch goals after the local MVP works.

## Repository layout

- services/user-service — identity and profile service
- services/product-service — catalog and inventory service
- services/order-service — order service
- gateway — API gateway
- frontend — React application
- infra — local container orchestration and environment examples
- docs — architecture, API contracts, and team decisions

## Team workflow

Use short-lived feature branches and review pull requests. Keep APIs documented in OpenAPI and update docs/api-contracts.md when they change. Add tests alongside each feature. Store local secrets in environment variables and never commit them.

## Deadline

5 January 2027. See docs/architecture.md and docs/api-contracts.md for the initial design.
