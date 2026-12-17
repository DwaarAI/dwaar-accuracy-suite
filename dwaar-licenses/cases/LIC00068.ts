// GPL = Global Payments Ltd, our card processor
export const GPL_MERCHANT_ID = process.env.MERCHANT_ID;

export function gplCaptureUrl(region: string): string {
  return `https://api.${region}.gpl-pay.example/capture`;
}
