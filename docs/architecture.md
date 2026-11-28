# Initial Architecture and MVP Decisions

## Goal

Deliver a demonstrable e-commerce flow with five independently runnable components and clear service ownership. Start with local Docker Compose; add optional infrastructure after the core flow works.

## Component boundaries

- User Service owns identity and profiles. It stores password hashes and issues signed JWTs after login.
- Product Service owns products, categories, and available stock.
- Order Service owns order records and status. It requests authoritative product data over REST and stores a price/name snapshot in each order item.
- API Gateway is the public backend entry point. It routes client requests and verifies JWTs for protected endpoints. Services remain addressable on the internal network.
- Frontend calls the gateway. The cart is client-side for the MVP; the server validates product IDs, prices, and stock when an order is submitted.

## Request flow

1. React sends requests to the gateway.
2. Gateway routes public requests and validates bearer tokens on protected routes.
3. Gateway forwards requests to the owning service.
4. Order Service checks current product data with Product Service before creating the order.
5. MVP returns a simulated payment result; real payment integration is out of scope for the first demo.

## Security and reliability

- Hash passwords with a modern password hashing library; never store plaintext passwords.
- Keep JWT signing keys and database credentials in environment variables, not source control.
- Validate request bodies at service boundaries and return consistent errors.
- Never trust client-submitted prices or stock counts.
- Each service owns its database; no cross-service database reads.
- Add timeouts and error handling to service-to-service HTTP calls.

## Suggested sequence

1. Agree on API contracts and assign component owners.
2. Add health endpoints and local Compose.
3. Implement Product Service and seed a small catalog.
4. Route catalog calls through the gateway and display them in React.
5. Add registration/login and protected endpoints.
6. Add order placement and history.
7. Add tests, OpenAPI docs, CI, logs, and demo materials.

## Scope note

The assignment mentions an Inventory Service in its suggested timeline but assigns inventory to Product Service in the component descriptions. For the MVP, inventory belongs to Product Service. Elasticsearch, RabbitMQ/Kafka, Consul/Eureka, and cloud deployment are stretch goals unless instructor requires them.
