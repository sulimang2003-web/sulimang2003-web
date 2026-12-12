import "server-only";

/**
 * Structured security/audit log (JSON lines → stdout; Cloudflare/Netlify keep these in their log viewer).
 * NEVER pass passwords, tokens, cookies or card data. Emails are masked.
 */
const mask = (e: string) => e.replace(/^(.).*(@.*)$/, "$1***$2");

export type SecEvent =
  | "login_failed" | "login_ok" | "login_blocked" | "logout"
  | "admin_write" | "upload_ok" | "upload_rejected"
  | "order_created" | "order_rejected" | "csrf_blocked" | "rate_limited" | "unauthorized";

export function secLog(event: SecEvent, data: Record<string, string | number | boolean | undefined> = {}) {
  const safe = Object.fromEntries(
    Object.entries(data).map(([k, v]) => [k, typeof v === "string" ? (k === "email" ? mask(v) : v.slice(0, 120)) : v]),
  );
  console.log(JSON.stringify({ t: new Date().toISOString(), sec: event, ...safe }));
}
