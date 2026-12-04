// Pure helper for the public bag counter. No Deno or Node specific APIs.

export const TARGET_BAGS = 600;
export const BAG_PENCE = 4000; // £40 sponsors one winter bag

/** One bag for every full £40 of each paid one-off gift. Monthly gifts are not counted. */
export function bagsFromPence(amounts: number[]): number {
  let bags = 0;
  for (const p of amounts) {
    if (Number.isFinite(p) && p >= BAG_PENCE) bags += Math.floor(p / BAG_PENCE);
  }
  return bags;
}

/** Whole bags funded outside the donation page, for example a grant paid straight into the charity bank account. */
export function bagsFromAdjustments(adjustments: number[]): number {
  let bags = 0;
  for (const n of adjustments) {
    if (Number.isInteger(n) && n > 0) bags += n;
  }
  return bags;
}

export function buildCountResponse(amounts: number[], adjustments: number[] = []): { sponsored: number; target: number } {
  return { sponsored: bagsFromPence(amounts) + bagsFromAdjustments(adjustments), target: TARGET_BAGS };
}
