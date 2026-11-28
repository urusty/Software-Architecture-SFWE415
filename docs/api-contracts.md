# Initial API Contracts

All client requests go through the API Gateway under /api/v1. Use JSON. Protected requests include Authorization: Bearer <JWT>. Refine exact schemas and error envelopes as a team before implementation.

## User Service

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | /users/register | No | Create account and return safe profile |
| POST | /users/login | No | Verify credentials and return JWT/profile |
| GET | /users/me | Yes | Get current profile |
| PATCH | /users/me | Yes | Update profile/preferences |

Registration fields: email, password, displayName. Never return password hashes.

## Product Service

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | /products | No | List products; q, category, page, pageSize filters |
| GET | /products/{id} | No | Product details |
| GET | /categories | No | List categories |
| POST | /products | Admin later | Create product |
| PATCH | /products/{id}/stock | Internal/admin | Adjust stock |

Product response fields: id, name, description, category_id, price_minor, currency, stock. price_minor is an integer in the smallest currency unit (for example, cents); the initial service default is USD. Revisit the currency with the team before integration.

## Order Service

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | /orders | Yes | Create order from product IDs and quantities |
| GET | /orders | Yes | List current account orders |
| GET | /orders/{id} | Yes | Get one order belonging to current account |

Client sends product IDs and quantities only. Order Service obtains authoritative names, prices, and availability from Product Service, then saves an immutable item snapshot and simulated payment status. Order owner comes from the verified JWT subject, never a client-supplied user ID.

## Health and decisions

Each component should expose /health for local orchestration. The team still needs to choose an admin/demo strategy, currency, JWT claims and key handling, and standard error/pagination shapes.
