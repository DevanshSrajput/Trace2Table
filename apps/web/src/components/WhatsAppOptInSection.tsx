"use client";

import { CheckCircle2, MessageSquare, Send } from "lucide-react";
import { useState } from "react";

import { sendDemoChatAction, submitConsent, trackEvent } from "@/lib/api";
import type { ChatQuickReply, ConsentResponse } from "@/lib/types";

interface WhatsAppOptInSectionProps {
  sessionId: string;
  qrCodeId: string;
  productId: string;
  batchId: string;
  productName: string;
}

interface ChatMessage {
  sender: "assistant" | "user";
  text: string;
}

export function WhatsAppOptInSection({
  sessionId,
  qrCodeId,
  productId,
  batchId,
  productName,
}: WhatsAppOptInSectionProps) {
  // Mandatory domain invariant: opt-in checkbox starts unchecked by default.
  const [isChecked, setIsChecked] = useState(false);
  const [phoneInput, setPhoneInput] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [consentResult, setConsentResult] = useState<ConsentResponse | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const [isChatOpen, setIsChatOpen] = useState(false);
  const [chatLoading, setChatLoading] = useState(false);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [quickReplies, setQuickReplies] = useState<ChatQuickReply[]>([]);

  async function handleConsentSubmit(targetStatus: "granted" | "withdrawn") {
    setErrorMsg(null);
    setIsSubmitting(true);
    try {
      await trackEvent({
        event_name: "whatsapp_cta_clicked",
        session_id: sessionId,
        qr_code_id: qrCodeId,
        product_id: productId,
        batch_id: batchId,
        properties: { action: targetStatus },
      });
      const res = await submitConsent({
        status: targetStatus,
        session_id: sessionId,
        qr_code_id: qrCodeId,
        product_id: productId,
        batch_id: batchId,
        phone_e164: phoneInput.trim() || undefined,
      });
      setConsentResult(res);
      if (targetStatus === "withdrawn") {
        setIsChecked(false);
      }
    } catch (err) {
      setErrorMsg(err instanceof Error ? err.message : "Could not update demo preference.");
    } finally {
      setIsSubmitting(false);
    }
  }

  async function openChatPreview() {
    setIsChatOpen(true);
    if (messages.length > 0) return;
    setChatLoading(true);
    try {
      const res = await sendDemoChatAction({
        product_id: productId,
        batch_id: batchId,
        action: "greeting",
      });
      setMessages([{ sender: "assistant", text: res.reply }]);
      setQuickReplies(res.quick_replies);
    } finally {
      setChatLoading(false);
    }
  }

  async function handleQuickReply(item: ChatQuickReply) {
    setMessages((prev) => [...prev, { sender: "user", text: item.label }]);
    setChatLoading(true);
    try {
      const res = await sendDemoChatAction({
        product_id: productId,
        batch_id: batchId,
        action: item.id,
      });
      setMessages((prev) => [...prev, { sender: "assistant", text: res.reply }]);
      setQuickReplies(res.quick_replies);
    } finally {
      setChatLoading(false);
    }
  }

  return (
    <section
      aria-labelledby="whatsapp-optin-heading"
      className="rounded-2xl border border-border bg-paper p-5 sm:p-6"
    >
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-leaf-text">
            Optional Updates
          </p>
          <h2 id="whatsapp-optin-heading" className="mt-1 font-display text-xl text-ink">
            Recipe notes &amp; gentle reorder reminders
          </h2>
        </div>
        <MessageSquare className="h-5 w-5 shrink-0 text-forest" aria-hidden="true" />
      </div>

      <p className="mt-2 text-sm leading-relaxed text-muted">
        Only opt in if you want seasonal recipe ideas and refill reminders for {productName} on
        WhatsApp. Batch details and report downloads always remain open without opting in.
      </p>

      <div className="mt-4 space-y-3 rounded-xl border border-border bg-oat/70 p-4">
        <label className="flex cursor-pointer items-start gap-3">
          <input
            type="checkbox"
            checked={isChecked}
            onChange={(e) => setIsChecked(e.target.checked)}
            className="mt-1 h-5 w-5 shrink-0 rounded border-border accent-forest"
          />
          <span className="text-sm leading-snug text-ink">
            Yes, record my demo opt-in for WhatsApp recipe &amp; reorder updates (unchecked by
            default; no real message is sent in prototype mode).
          </span>
        </label>

        <div>
          <label htmlFor="demo-whatsapp-phone" className="block text-xs font-medium text-muted">
            Demo contact number (optional — leave blank for anonymous simulation)
          </label>
          <input
            id="demo-whatsapp-phone"
            type="tel"
            value={phoneInput}
            onChange={(e) => setPhoneInput(e.target.value)}
            placeholder="+91 90000 00000 (Demo only)"
            className="mt-1.5 min-h-[44px] w-full min-w-0 rounded-xl border border-border bg-paper px-3.5 text-base sm:text-sm text-ink placeholder:text-muted/70"
          />
        </div>

        <div className="flex flex-col gap-2.5 pt-1 sm:flex-row sm:items-center">
          <button
            type="button"
            disabled={!isChecked || isSubmitting}
            onClick={() => handleConsentSubmit("granted")}
            className="inline-flex min-h-[44px] items-center justify-center gap-2 rounded-xl bg-forest px-4 py-2.5 text-sm font-semibold text-paper hover:bg-forest-hover disabled:cursor-not-allowed disabled:opacity-50 transition-colors"
          >
            Save demo opt-in
          </button>

          {consentResult?.status === "granted" && (
            <button
              type="button"
              disabled={isSubmitting}
              onClick={() => handleConsentSubmit("withdrawn")}
              className="inline-flex min-h-[44px] items-center justify-center rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-medium text-ink hover:bg-oat transition-colors"
            >
              Withdraw opt-in
            </button>
          )}

          <button
            type="button"
            onClick={openChatPreview}
            className="inline-flex min-h-[44px] items-center justify-center gap-2 rounded-xl border border-border bg-paper px-4 py-2.5 text-sm font-medium text-forest hover:bg-oat transition-colors"
          >
            <Send className="h-4 w-4" aria-hidden="true" />
            Preview interactive chat
          </button>
        </div>

        {errorMsg && (
          <p role="alert" className="text-sm font-medium text-clay-text">
            {errorMsg}
          </p>
        )}

        {consentResult && (
          <div
            aria-live="polite"
            className="flex items-start gap-2 rounded-xl border border-leaf/40 bg-paper p-3 text-sm text-ink"
          >
            <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-forest" aria-hidden="true" />
            <div>
              <p className="font-medium">
                Consent {consentResult.status} ({consentResult.consent_text_version})
              </p>
              <p className="text-xs text-muted">{consentResult.message}</p>
            </div>
          </div>
        )}
      </div>

      {isChatOpen && (
        <div
          aria-label="Interactive WhatsApp chat demo"
          className="mt-4 overflow-hidden rounded-2xl border border-border bg-oat"
        >
          <div className="flex items-center justify-between border-b border-border bg-paper px-4 py-2.5">
            <div className="flex items-center gap-2">
              <span className="h-2.5 w-2.5 rounded-full bg-leaf" aria-hidden="true" />
              <span className="text-sm font-semibold text-ink">WhatsApp Companion</span>
              <span className="rounded-full bg-oat px-2 py-0.5 text-xs font-medium text-clay-text">
                Interactive demo
              </span>
            </div>
            <button
              type="button"
              onClick={() => setIsChatOpen(false)}
              className="min-h-[36px] rounded-lg px-2.5 text-xs font-medium text-muted hover:bg-oat hover:text-ink"
            >
              Hide
            </button>
          </div>

          <div className="space-y-2.5 p-4" aria-live="polite">
            {messages.map((msg, idx) => (
              <div
                key={`${msg.sender}-${idx}`}
                className={`max-w-[90%] break-words rounded-xl px-3.5 py-2.5 text-sm leading-relaxed ${
                  msg.sender === "assistant"
                    ? "bg-paper text-ink border border-border"
                    : "ml-auto bg-forest text-paper"
                }`}
              >
                {msg.text}
              </div>
            ))}
            {chatLoading && <p className="text-xs text-muted">Loading scripted reply…</p>}
          </div>

          <div className="flex flex-wrap gap-2 border-t border-border bg-paper p-3">
            {quickReplies.map((qr) => (
              <button
                key={qr.id}
                type="button"
                disabled={chatLoading}
                onClick={() => handleQuickReply(qr)}
                className="min-h-[40px] rounded-full border border-border bg-oat px-3.5 py-1.5 text-xs font-medium text-ink hover:border-forest hover:text-forest transition-colors"
              >
                {qr.label}
              </button>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}
