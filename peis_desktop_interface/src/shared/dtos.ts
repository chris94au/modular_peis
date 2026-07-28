import { z } from 'zod';

export interface ResearchRequest {
  question: string;
  contextScope?: string[];
}

export const SourceViewDTOSchema = z.object({
  id: z.string(),
  name: z.string(),
  url: z.string(),
  sourceType: z.string(),
});

export const EvidenceViewDTOSchema = z.object({
  id: z.string(),
  claimId: z.string(),
  evidenceType: z.string(),
  reference: z.string(),
  evidenceStrength: z.number(),
  relation: z.string(),
});

export const ClaimViewDTOSchema = z.object({
  id: z.string(),
  statement: z.string(),
  extractionConfidence: z.number(), // Semantische Trennung: Keine implizite Wahrheitsbewertung
});

export const ResearchReportViewDTOSchema = z.object({
  id: z.string(),
  question: z.string(),
  summary: z.string(),
  claims: z.array(ClaimViewDTOSchema),
  evidence: z.array(EvidenceViewDTOSchema),
  sources: z.array(SourceViewDTOSchema),
  uncertainties: z.array(z.string()),
});

export type SourceViewDTO = z.infer<typeof SourceViewDTOSchema>;
export type EvidenceViewDTO = z.infer<typeof EvidenceViewDTOSchema>;
export type ClaimViewDTO = z.infer<typeof ClaimViewDTOSchema>;
export type ResearchReportViewDTO = z.infer<typeof ResearchReportViewDTOSchema>;

export interface ResearchResponse {
  success: boolean;
  data?: ResearchReportViewDTO;
  error?: string;
}