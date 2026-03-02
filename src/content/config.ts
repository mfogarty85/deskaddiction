import { defineCollection, z } from 'astro:content';

const setups = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    heroImage: z.string(),
    source: z.enum(['reddit', 'instagram', 'original', 'submitted']),
    sourceUrl: z.string().optional(),
    sourceAuthor: z.string().optional(),
    tags: z.array(z.string()),
    style: z.enum(['minimal', 'battlestation', 'cozy', 'productivity', 'creative', 'gaming']),
    budget: z.enum(['budget', 'mid-range', 'premium', 'baller']),
    estimatedCostAUD: z.number(),
    featured: z.boolean().default(false),
    products: z.array(
      z.object({
        name: z.string(),
        category: z.string(),
        amazonAsin: z.string(),
        priceAUD: z.number(),
        note: z.string().optional(),
      })
    ),
  }),
});

const gear = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    category: z.enum([
      'monitors',
      'keyboards',
      'mice',
      'desks',
      'chairs',
      'lighting',
      'audio',
      'webcams',
      'accessories',
      'cables-management',
      'decor',
    ]),
    heroImage: z.string(),
    amazonAsin: z.string(),
    priceAUD: z.number(),
    rating: z.number().min(1).max(5),
    proscons: z.object({
      pros: z.array(z.string()),
      cons: z.array(z.string()),
    }),
    specs: z.record(z.string()),
    tags: z.array(z.string()),
    featured: z.boolean().default(false),
    bestFor: z.string(),
  }),
});

const blog = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.date(),
    updatedDate: z.date().optional(),
    heroImage: z.string(),
    category: z.enum(['guides', 'comparisons', 'news', 'tips']),
    tags: z.array(z.string()),
    featured: z.boolean().default(false),
    affiliateProducts: z
      .array(
        z.object({
          name: z.string(),
          amazonAsin: z.string(),
          priceAUD: z.number(),
        })
      )
      .optional(),
  }),
});

export const collections = { setups, gear, blog };
