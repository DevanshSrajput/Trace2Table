import { AdminDashboardClient } from "@/components/AdminDashboardClient";
import { DemoBanner } from "@/components/DemoBanner";
import { fetchAdminEvents, fetchAdminOverview, fetchProducts } from "@/lib/api";

export default async function AdminPage() {
  try {
    const [overview, events, products] = await Promise.all([
      fetchAdminOverview({ days: 30 }),
      fetchAdminEvents({ limit: 20 }),
      fetchProducts(),
    ]);

    return (
      <div className="min-h-screen">
        <DemoBanner />
        <AdminDashboardClient
          initialOverview={overview}
          initialEvents={events}
          products={products}
        />
      </div>
    );
  } catch {
    return (
      <div className="min-h-screen">
        <DemoBanner />
        <main className="mx-auto max-w-xl px-4 py-12 text-center">
          <div className="rounded-2xl border border-border bg-paper p-6 space-y-2">
            <h1 className="font-display text-2xl text-ink">Dashboard unavailable</h1>
            <p className="text-sm text-muted">
              Ensure the FastAPI backend is running on port 8000 to view live event-derived metrics.
            </p>
          </div>
        </main>
      </div>
    );
  }
}
