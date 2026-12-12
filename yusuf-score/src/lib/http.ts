import "server-only";
import { NextResponse, type NextRequest } from "next/server";

/** Reject cross-site POSTs (basic CSRF defence for JSON endpoints). */
export function sameOrigin(req: NextRequest) {
  const site = req.headers.get("sec-fetch-site");
  if (site && site !== "same-origin" && site !== "none") return false;
  const origin = req.headers.get("origin");
  if (!origin) return true; // same-origin fetches from older browsers / server-side calls
  try {
    return new URL(origin).host === req.headers.get("host");
  } catch {
    return false;
  }
}

const buckets = new Map<string, { n: number; reset: number }>();
/** Tiny fixed-window limiter (per instance). Swap for Upstash/Redis in multi-instance deployments. */
export function limit(key: string, max: number, windowMs: number) {
  const now = Date.now();
  if (buckets.size > 5000) for (const [k, v] of buckets) if (v.reset < now) buckets.delete(k);
  const b = buckets.get(key);
  if (!b || b.reset < now) {
    buckets.set(key, { n: 1, reset: now + windowMs });
    return true;
  }
  b.n += 1;
  return b.n <= max;
}

/** Client IP. Prefers headers set by the edge (Cloudflare / Netlify) that a client cannot forge. */
export const ipFromHeaders = (h: Headers) =>
  h.get("cf-connecting-ip") || h.get("x-nf-client-connection-ip") || h.get("x-real-ip") || h.get("x-forwarded-for")?.split(",").pop()?.trim() || "unknown";
export const clientIp = (req: NextRequest) => ipFromHeaders(req.headers);

export const jsonError = (error: string, status: number) => NextResponse.json({ error }, { status });
