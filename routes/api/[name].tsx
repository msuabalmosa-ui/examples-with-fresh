import { define } from "../../utils.ts";

export const handler = define.handlers({
  GET(ctx) {
    const name = ctx.params.name;
    // ⚡ Bolt: Cache API response at edge/client since it's purely derivative of the URL parameter
    return new Response(
      `Hello, ${name.charAt(0).toUpperCase() + name.slice(1)}!`,
      {
        headers: {
          "Cache-Control": "public, max-age=3600, s-maxage=86400",
        },
      },
    );
  },
});
