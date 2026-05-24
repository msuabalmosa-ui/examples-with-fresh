## 2024-05-24 - Unnecessary global logging middleware

**Learning:** Found a logger middleware (`exampleLoggerMiddleware`) globally
added to the App, which intercepts every request (including static file
requests) to synchronously log `${ctx.req.method} ${ctx.req.url}`. Global
interceptors in Fresh for logging on every request string parsing and printing
can add up to request processing time, especially in high-volume situations or
for static assets. **Action:** Remove the logger middleware or limit it to
specific paths. Removing the generic `exampleLoggerMiddleware` since the
comments state "feel free to delete this!".
