export const AMAZON_AU_TAG = 'deskaddiction-22';

export function buildAmazonUrl(asin: string): string {
  return `https://www.amazon.com.au/dp/${asin}?tag=${AMAZON_AU_TAG}`;
}
