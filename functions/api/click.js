// Cloudflare Pages Function: POST /api/click. Counts button clicks per day, page and button, nothing else.
// Needs a D1 binding named CLICKS (database site-clicks, table clicks). Without it, clicks are ignored.
// No cookies, no IP address, no browser details and no visitor ID are read or stored.
const SITE = "reelsblocker.app";
const EVENTS = ["play", "notify", "waitlist"];

export async function onRequestPost({ request, env }) {
  const done = new Response(null, { status: 204, headers: { "cache-control": "no-store" } });
  const self = new URL(request.url);
  if (self.hostname !== SITE || request.headers.get("origin") !== self.origin || !env.CLICKS) return done;
  let body;
  try { body = JSON.parse((await request.text()).slice(0, 300)) || {}; } catch { return done; }
  const page = typeof body.page === "string" ? body.page : "";
  if (!EVENTS.includes(body.event) || !/^\/[a-z0-9\/-]{0,100}$/.test(page)) return done;
  const known = await env.ASSETS.fetch(new URL(page, self.origin));
  if (known.status !== 200) return done;
  await env.CLICKS.prepare(
    "INSERT INTO clicks (day, site, event, page, n) VALUES (?1, ?2, ?3, ?4, 1) " +
    "ON CONFLICT (day, site, event, page) DO UPDATE SET n = n + 1"
  ).bind(new Date().toISOString().slice(0, 10), SITE, body.event, page).run();
  return done;
}

export async function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { allow: "POST" } });
}
