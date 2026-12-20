"use client";

const STORAGE_KEY = "trace2table_demo_session_id";

/** Return or create an anonymous browser session identifier (contains zero PII). */
export function getDemoSessionId(): string {
  if (typeof window === "undefined") {
    return "ssr-demo-session";
  }
  const existing = window.sessionStorage.getItem(STORAGE_KEY);
  if (existing && existing.length >= 8) {
    return existing;
  }
  const generated = `t2t-${Math.random().toString(36).slice(2, 10)}-${Date.now().toString(36)}`;
  window.sessionStorage.setItem(STORAGE_KEY, generated);
  return generated;
}
