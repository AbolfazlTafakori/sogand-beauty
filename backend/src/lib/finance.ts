export interface ArtistCommissionInput {
  grossSales: number;
  commissionRate: number;
  materialDeduction: number;
  status?: string;
}

export function computeArtistNetCommission(artist: ArtistCommissionInput): number {
  const gross = Math.round(Number(artist.grossSales) || 0);
  const rate = Number(artist.commissionRate) || 0;
  const deduction = Math.round(Number(artist.materialDeduction) || 0);
  return Math.round(gross * (rate / 100)) - deduction;
}

export function computeCommissionSummary<T extends ArtistCommissionInput>(artists: T[]) {
  return artists.reduce(
    (acc, artist) => {
      const gross = Math.round(Number(artist.grossSales) || 0);
      const net = computeArtistNetCommission(artist);
      acc.totalGross += gross;
      acc.totalNet += net;
      if (artist.status === 'PAID' || artist.status === 'paid') {
        acc.paidCommission += net;
      } else {
        acc.pendingCommission += net;
        acc.pendingCount += 1;
      }
      acc.salonNetProfit = acc.totalGross - acc.totalNet;
      return acc;
    },
    {
      totalGross: 0,
      totalNet: 0,
      paidCommission: 0,
      pendingCommission: 0,
      pendingCount: 0,
      salonNetProfit: 0
    }
  );
}

export interface CheckoutItemInput {
  unitPrice: number;
  quantity: number;
}

export interface CheckoutPromoInput {
  code: string;
  discountPercent: number;
  minOrderAmount: number;
  maxUses: number | null;
  usedCount: number;
  expiresAt: Date | null;
  isActive: boolean;
}

export function computeCheckoutTotals(params: {
  items: CheckoutItemInput[];
  promo?: CheckoutPromoInput | null;
  redeemPointsCount?: number;
  availablePoints?: number;
  pointValueToman?: number;
}) {
  const subtotal = params.items.reduce(
    (sum, item) => sum + Math.round(item.unitPrice) * Math.max(1, Math.round(item.quantity)),
    0
  );

  let discountAmount = 0;
  let appliedPromoCode: string | null = null;

  if (params.promo) {
    const p = params.promo;
    const notExpired = !p.expiresAt || p.expiresAt.getTime() > Date.now();
    const underLimit = p.maxUses === null || p.usedCount < p.maxUses;
    if (p.isActive && notExpired && underLimit && subtotal >= p.minOrderAmount) {
      discountAmount = Math.round(subtotal * (p.discountPercent / 100));
      appliedPromoCode = p.code;
    }
  }

  const afterPromo = Math.max(0, subtotal - discountAmount);
  const unitValue = params.pointValueToman ?? 100; // 100 Toman per Blossom point (650 pts = 65,000 Toman)
  const requestedPoints = Math.max(0, Math.min(params.redeemPointsCount ?? 0, params.availablePoints ?? 0));
  const maxPointDiscount = requestedPoints * unitValue;
  const pointsDiscount = subtotal > 0 ? Math.min(afterPromo, maxPointDiscount) : 0;
  const pointsRedeemed = unitValue > 0 ? Math.ceil(pointsDiscount / unitValue) : 0;
  const totalAmount = Math.max(0, afterPromo - pointsDiscount);

  return {
    subtotal,
    discountAmount,
    appliedPromoCode,
    pointsRedeemed,
    pointsDiscount,
    totalAmount
  };
}
