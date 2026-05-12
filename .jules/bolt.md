## 2026-05-12 - Pure Derivative API Responses caching
**Learning:** Fresh endpoints that return responses derived purely from route parameters (like `/api/[name]`) are excellent candidates for edge/client caching, reducing unnecessary server computations.
**Action:** Always add Cache-Control headers to API endpoints that return deterministic output based entirely on the URL/parameters.
