import { DemoBanner } from "@/components/DemoBanner";
import { ReorderCheckoutClient } from "@/components/ReorderCheckoutClient";
import { fetchProducts } from "@/lib/api";

export default async function ReorderPage({
  params,
  searchParams,
}: {
  params: Promise<{ productId: string }>;
  searchParams: Promise<{ qrCodeId?: string; batchId?: string }>;
}) {
  const { productId } = await params;
  const query = await searchParams;
  const products = await fetchProducts().catch(() => []);

  return (
    <div className="min-h-screen">
      <DemoBanner />
      <ReorderCheckoutClient
        products={products}
        initialProductId={productId}
        defaultMode="one_time"
        qrCodeId={query.qrCodeId ?? null}
        batchId={query.batchId ?? null}
      />
    </div>
  );
}
