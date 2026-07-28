import { z } from 'zod';

export const MetadataSchema = z.object({
  author: z.string(),
  timestamp: z.string().datetime(),
  source: z.string(),
});

export const EvidenceSchema = z.object({
  id: z.string().uuid(),
  sourceId: z.string(),
  snippet: z.string(),
  confidence: z.number().min(0).max(1),
  metadata: MetadataSchema,
});

export const ClaimSchema = z.object({
  id: z.string().uuid(),
  description: z.string(),
  evidences: z.array(EvidenceSchema),
  metadata: MetadataSchema,
});

export const GetClaimRequestSchema = z.object({
  claimId: z.string().uuid(),
});

export const GetClaimResponseSchema = z.object({
  success: z.boolean(),
  data: ClaimSchema.optional(),
  error: z.string().optional(),
});

export type Metadata = z.infer<typeof MetadataSchema>;
export type Evidence = z.infer<typeof EvidenceSchema>;
export type Claim = z.infer<typeof ClaimSchema>;
export type GetClaimRequest = z.infer<typeof GetClaimRequestSchema>;
export type GetClaimResponse = z.infer<typeof GetClaimResponseSchema>;