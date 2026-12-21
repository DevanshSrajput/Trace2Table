import AxeBuilder from "@axe-core/playwright";
import { expect, type Page, test } from "@playwright/test";

async function assertMobileAlignment(page: Page, routeLabel: string) {
  const report = await page.evaluate(() => {
    const viewportW = document.documentElement.clientWidth;
    const scrollW = document.documentElement.scrollWidth;
    const header = document.querySelector("header");
    const headerRect = header ? header.getBoundingClientRect() : null;

    const clippedControls: string[] = [];
    const elements = document.querySelectorAll("a, button, input, select");
    elements.forEach((el) => {
      const style = window.getComputedStyle(el);
      if (style.display === "none" || style.visibility === "hidden") return;
      const rect = el.getBoundingClientRect();
      if (rect.width === 0 || rect.height === 0) return;
      if (rect.right > viewportW + 1 || rect.left < -1) {
        clippedControls.push(
          `${el.tagName.toLowerCase()}(${(el.textContent || "").trim().slice(0, 24)}): left=${Math.round(rect.left)}, right=${Math.round(rect.right)}, vw=${viewportW}`
        );
      }
    });

    return {
      viewportW,
      scrollW,
      headerHeight: headerRect ? Math.round(headerRect.height) : 0,
      clippedControls,
    };
  });

  expect(report.scrollW, `${routeLabel}: horizontal overflow detected`).toBeLessThanOrEqual(
    report.viewportW
  );
  expect(report.headerHeight, `${routeLabel}: header wrapped too tall`).toBeLessThanOrEqual(76);
  expect(report.clippedControls, `${routeLabel}: controls extend beyond viewport`).toEqual([]);
}

test.describe("Trace2Table Mobile Alignment, Core Journey & WCAG 2.2 AA", () => {
  test("every route renders cleanly with zero mobile overflow or clipped controls", async ({
    page,
  }) => {
    const routes = [
      "/",
      "/q/DEMO-QR-TOOR-001",
      "/q/DEMO-QR-RETIRED-001",
      "/product/organic-toor-dal",
      "/reorder/11111111-1111-4111-8111-111111111101",
      "/subscription?productId=11111111-1111-4111-8111-111111111101",
      "/admin",
    ];

    for (const route of routes) {
      await page.goto(route);
      await page.waitForLoadState("networkidle");
      await assertMobileAlignment(page, route);
    }
  });

  test("QR -> report without consent -> opt-in + chat -> reorder -> admin dashboard", async ({
    page,
  }) => {
    const consoleErrors: string[] = [];
    page.on("console", (msg) => {
      if (msg.type() === "error") consoleErrors.push(msg.text());
    });

    // 1. Open active QR route
    await page.goto("/q/DEMO-QR-TOOR-001");
    await expect(
      page.getByRole("heading", { name: "Organic Toor Dal (Demo)", level: 1 })
    ).toBeVisible();
    await expect(page.getByText("DEMO-BATCH-001").first()).toBeVisible();
    await assertMobileAlignment(page, "/q/DEMO-QR-TOOR-001");

    // 2. Open report WITHOUT checking marketing consent & verify modal alignment
    const checkbox = page.getByRole("checkbox");
    await expect(checkbox).not.toBeChecked();
    await page.getByRole("button", { name: /View batch report/i }).click();
    await expect(page.getByRole("dialog")).toBeVisible();
    await expect(page.getByRole("link", { name: /Download PDF/i })).toBeVisible();
    await assertMobileAlignment(page, "ReportViewerModal");
    await page.getByRole("button", { name: /Close modal/i }).click();

    // 3. Automated WCAG 2.2 AA scan on QR landing
    const qrAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag22aa"])
      .analyze();
    expect(qrAxe.violations).toEqual([]);

    // 4. Optional WhatsApp opt-in + scripted chat preview
    await checkbox.check();
    await page.getByRole("button", { name: /Save demo opt-in/i }).click();
    await expect(page.getByText(/Consent granted/i)).toBeVisible();

    await page.getByRole("button", { name: /Preview interactive chat/i }).click();
    await expect(page.getByText(/Interactive demo/i)).toBeVisible();
    await assertMobileAlignment(page, "WhatsAppChatOpen");

    // 5. Simulated reorder (zero payment fields)
    await page.getByRole("link", { name: /Simulate reorder/i }).click();
    await expect(page.getByRole("heading", { name: /Reorder your staple/i })).toBeVisible();
    await assertMobileAlignment(page, "/reorder");
    await page.getByRole("button", { name: /Confirm simulated reorder/i }).click();
    await expect(page.getByText(/Simulated reorder confirmed/i)).toBeVisible();

    // 6. Verify admin dashboard mobile cards & passes axe
    await page.getByRole("link", { name: /View event in Admin Dashboard/i }).click();
    await expect(page.getByRole("heading", { name: /QR Engagement Dashboard/i })).toBeVisible();
    await assertMobileAlignment(page, "/admin");
    const adminAxe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag22aa"])
      .analyze();
    expect(adminAxe.violations).toEqual([]);

    expect(consoleErrors).toEqual([]);
  });
});
