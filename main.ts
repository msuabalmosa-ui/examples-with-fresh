import { App, staticFiles } from "fresh";
import { define, type State } from "./utils.ts";

export const app = new App<State>();

app.use(staticFiles());

// this is the same as the /api/:name route defined via a file. feel free to delete this!
app.get("/api2/:name", (ctx) => {
  const name = ctx.params.name;
  // ⚡ Bolt Performance Optimization:
  // Adding Cache-Control header to static-like API responses.
  // Impact: Reduces server load and latency for repeated requests by allowing CDNs and browsers to cache the result.
  return new Response(
    `Hello, ${name.charAt(0).toUpperCase() + name.slice(1)}!`,
    {
      headers: {
        "Cache-Control": "public, max-age=3600",
      },
    },
  );
});

// this can also be defined via a file. feel free to delete this!
const exampleLoggerMiddleware = define.middleware((ctx) => {
  console.log(`${ctx.req.method} ${ctx.req.url}`);
  return ctx.next();
});
app.use(exampleLoggerMiddleware);

// Include file-system based routes here
app.fsRoutes();
