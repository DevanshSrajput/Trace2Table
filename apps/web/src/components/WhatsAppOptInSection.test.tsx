import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { WhatsAppOptInSection } from "@/components/WhatsAppOptInSection";

describe("WhatsAppOptInSection domain guardrails", () => {
  it("renders marketing opt-in checkbox unchecked by default and keeps submit disabled until checked", () => {
    render(
      <WhatsAppOptInSection
        sessionId="test-session-1"
        qrCodeId="qr-1"
        productId="prod-1"
        batchId="batch-1"
        productName="Organic Toor Dal (Demo)"
      />
    );

    const checkbox = screen.getByRole("checkbox");
    expect(checkbox).not.toBeChecked();

    const submitButton = screen.getByRole("button", { name: /save demo opt-in/i });
    expect(submitButton).toBeDisabled();

    expect(
      screen.getByText(/Batch details and report downloads always remain open without opting in/i)
    ).toBeInTheDocument();
  });
});
