// Cloudflare Pages Function: POST /api/waitlist (iPhone waitlist for reelsblocker.app)
// Needs one KV binding named WAITLIST (see SEO_REPORT.md, "Owner steps"). No third-party calls, no trackers.
// Stores: email (lower-cased), locale, source page, created time, status "pending". The IP address is never stored;
// a salted SHA-256 of it is kept for 1 hour only, to rate-limit (5 sign-ups per hour per address).
const LOCALES = ["en", "de", "fr", "sv"];
const EMAIL_RE = /^[^\s@<>()[\]\\,;:"]{1,64}@[A-Za-z0-9-]{1,63}(\.[A-Za-z0-9-]{1,63})+$/;
const MAX_PER_HOUR = 5;
const MSG = {
  en: { ok: "You're on the list. We'll email you once, when Reelquit is on iPhone.", bad: "Please check your email address and the consent box.", busy: "Too many tries. Please try again in an hour.", off: "The waitlist isn't open yet. Email support@reelsblocker.app instead." },
  de: { ok: "Du stehst auf der Liste. Wir schreiben dir einmal, wenn Reelquit fürs iPhone da ist.", bad: "Bitte prüfe deine E-Mail-Adresse und das Häkchen.", busy: "Zu viele Versuche. Bitte probier es in einer Stunde noch mal.", off: "Die Warteliste ist noch nicht offen. Schreib uns an support@reelsblocker.app." },
  fr: { ok: "C’est noté. On t’écrit une seule fois, quand Reelquit arrive sur iPhone.", bad: "Vérifie ton adresse e-mail et la case de consentement.", busy: "Trop d’essais. Réessaie dans une heure.", off: "La liste d’attente n’est pas encore ouverte. Écris à support@reelsblocker.app." },
  sv: { ok: "Du står på listan. Vi mejlar dig en gång, när Reelquit finns för iPhone.", bad: "Kontrollera din e-postadress och rutan för samtycke.", busy: "För många försök. Försök igen om en timme.", off: "Väntelistan är inte öppen än. Mejla support@reelsblocker.app." },
};

async function sha256(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function reply(request, lang, status, key, wantsJson) {
  const message = MSG[lang][key];
  if (wantsJson) {
    return new Response(JSON.stringify({ ok: status < 300, message }), {
      status,
      headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
    });
  }
  // Plain form post without JavaScript: go back to the page with a result flag.
  const self = new URL(request.url);
  let back;
  try { back = new URL(request.headers.get("referer") || "/", request.url); } catch { back = new URL("/", request.url); }
  if (back.origin !== self.origin) back = new URL("/", request.url);
  back.searchParams.set("waitlist", status < 300 ? "ok" : key);
  back.hash = "iphone";
  return Response.redirect(back.href, 303);
}

export async function onRequestPost({ request, env }) {
  const wantsJson = (request.headers.get("accept") || "").includes("application/json");
  let form;
  try { form = await request.formData(); } catch { return reply(request, "en", 400, "bad", wantsJson); }
  const loc = (form.get("locale") || "").toString();
  const lang = LOCALES.includes(loc) ? loc : "en";

  // Honeypot: people never fill the hidden "website" field. Answer as if it worked so bots learn nothing.
  if ((form.get("website") || "").toString().trim() !== "") return reply(request, lang, 200, "ok", wantsJson);

  const email = (form.get("email") || "").toString().trim().toLowerCase();
  if (email.length > 254 || !EMAIL_RE.test(email)) return reply(request, lang, 400, "bad", wantsJson);
  if (form.get("consent") !== "yes") return reply(request, lang, 400, "bad", wantsJson);
  if (!env.WAITLIST) return reply(request, lang, 503, "off", wantsJson);

  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const rlKey = "rl:" + (await sha256((env.WAITLIST_SALT || "reelquit-waitlist") + ip));
  const count = parseInt((await env.WAITLIST.get(rlKey)) || "0", 10);
  if (count >= MAX_PER_HOUR) return reply(request, lang, 429, "busy", wantsJson);
  await env.WAITLIST.put(rlKey, String(count + 1), { expirationTtl: 3600 });

  const source = (form.get("source") || "").toString().slice(0, 80).replace(/[^\w\/\-.]/g, "");
  const key = "email:" + (await sha256(email));
  if (!(await env.WAITLIST.get(key))) {
    await env.WAITLIST.put(key, JSON.stringify({
      email, locale: lang, source, created: new Date().toISOString(), status: "pending", list: "iphone",
    }));
  }
  return reply(request, lang, 200, "ok", wantsJson);
}

export async function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { allow: "POST" } });
}
