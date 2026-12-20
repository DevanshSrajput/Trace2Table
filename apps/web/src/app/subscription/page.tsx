import { DemoBanner } from "@/components/DemoBanner";
import { ReorderCheckoutClient } from "@/components/ReorderCheckoutClient";
import { fetchProducts } from "@/lib/api";

export default async function SubscriptionPage({
  searchParams,
}: {
  searchParams: Promise<{ productId?: string; qrCodeId?: string; batchId?: string }>;
}) {
  const query = await searchParams;
  const products = await fetchProducts().catch(() => []);

  return (
    <div className="min-h-screen">
      <DemoBanner />
      <ReorderCheckoutClient
        products={products}
        initialProductId={query.productId ?? products[0]?.id ?? ""}
        defaultMode="subscription"
        qrCodeId={query.qrCodeId ?? null}
        batchId={query.batchId ?? null}
      />
    </div>
  );
}
