import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		// A module's index.md also feeds its hub card. A typo such as
		// `order: "two"` or a missing thumbnail file fails the build with
		// the file name and field.
		schema: docsSchema({
			extend: ({ image }) =>
				z.object({
					category: z.string().optional(),
					order: z.number().optional(),
					thumbnail: image().optional(),
				}),
		}),
	}),
};
