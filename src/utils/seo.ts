import { AMAZON_AU_TAG } from './affiliate';

interface ProductData {
  name: string;
  description?: string;
  image?: string;
  priceAUD: number;
  rating?: number;
  asin?: string;
}

interface ArticleData {
  title: string;
  description: string;
  date: Date;
  updatedDate?: Date;
  image?: string;
  url: string;
}

export function generateProductSchema(product: ProductData): string {
  const schema: Record<string, unknown> = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    description: product.description || '',
    image: product.image || '',
    offers: {
      '@type': 'Offer',
      price: product.priceAUD.toFixed(2),
      priceCurrency: 'AUD',
      availability: 'https://schema.org/InStock',
    },
  };

  if (product.rating) {
    schema.aggregateRating = {
      '@type': 'AggregateRating',
      ratingValue: product.rating,
      bestRating: 5,
    };
  }

  return JSON.stringify(schema);
}

export function generateArticleSchema(post: ArticleData): string {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: post.title,
    description: post.description,
    image: post.image || '',
    datePublished: post.date.toISOString(),
    dateModified: (post.updatedDate || post.date).toISOString(),
    url: post.url,
    publisher: {
      '@type': 'Organization',
      name: 'DeskAddiction',
      url: 'https://deskaddiction.com',
    },
    author: {
      '@type': 'Organization',
      name: 'DeskAddiction',
    },
  };

  return JSON.stringify(schema);
}

export function generateWebsiteSchema(): string {
  const schema = {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    name: 'DeskAddiction',
    url: 'https://deskaddiction.com',
    description: 'Australian desk setup inspiration and gear reviews. Feed your desk addiction.',
    publisher: {
      '@type': 'Organization',
      name: 'DeskAddiction',
    },
  };

  return JSON.stringify(schema);
}
