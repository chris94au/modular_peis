import { z } from 'zod';
import {
  SourceViewDTOSchema,
  EvidenceViewDTOSchema,
  ClaimViewDTOSchema,
  ResearchReportViewDTOSchema,
  SourceViewDTO,
  EvidenceViewDTO,
  ClaimViewDTO,
  ResearchReportViewDTO,
} from '../dtos';

export const SourceSchema = SourceViewDTOSchema;
export const EvidenceSchema = EvidenceViewDTOSchema;
export const ClaimSchema = ClaimViewDTOSchema;
export const ResearchReportSchema = ResearchReportViewDTOSchema;

export const GetClaimRequestSchema = z.object({
  claimId: z.string().uuid(),
});

export const GetClaimResponseSchema = z.object({
  success: z.boolean(),
  data: ClaimSchema.optional(),
  error: z.string().optional(),
});

export type Source = SourceViewDTO;
export type Evidence = EvidenceViewDTO;
export type Claim = ClaimViewDTO;
export type ResearchReport = ResearchReportViewDTO;
export type GetClaimRequest = z.infer<typeof GetClaimRequestSchema>;
export type GetClaimResponse = z.infer<typeof GetClaimResponseSchema>;