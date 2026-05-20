import { define } from "../../utils.ts";

export const handler = define.handlers({
  GET(ctx) {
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
  },
});
