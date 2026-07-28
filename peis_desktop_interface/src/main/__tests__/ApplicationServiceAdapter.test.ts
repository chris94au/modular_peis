import { describe, it, expect, vi, beforeEach } from 'vitest';
import { PEISHttpClientAdapter } from '../services/ApplicationServiceAdapter';

describe('PEISHttpClientAdapter Hardening & Validation Tests', () => {
  let adapter: PEISHttpClientAdapter;
  const mockFetch = vi.fn();

  beforeEach(() => {
    vi.clearAllMocks();
    global.fetch = mockFetch;
    adapter = new PEISHttpClientAdapter('http://localhost:8000/api/v1/research');
  });

  it('should successfully map and validate compliant response data', async () => {
    const validResponse = {
      id: 'rep-1',
      question: 'Frage?',
      summary: 'Zusammenfassung',
      claims: [
        {
          id: 'c1',
          statement: 'Aussage',
          extractionConfidence: 0.9,
        },
      ],
      evidence: [],
      sources: [
        {
          id: 's1',
          name: 'Web',
          url: 'https://example.com',
          sourceType: 'WEB',
        },
      ],
      uncertainties: [],
    };
    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: async () => validResponse,
    });

    const result = await adapter.executeResearch({ question: 'Frage?' });

    console.log(result);
    expect(result.success).toBe(true);
    expect(result.data?.claims[0].extractionConfidence).toBe(0.9);
  });

  it('should reject malformed responses via Zod runtime validation', async () => {
    const malformedResponse = {
      id: 'rep-1',
      summary: 12345, // Fehlerhafter Datentyp (Zahl statt String)
      claims: [],
      evidence: [],
      sources: [],
      uncertainties: [],
    };

    mockFetch.mockResolvedValueOnce({
      ok: true,
      json: async () => malformedResponse,
    });

    const result = await adapter.executeResearch({ question: 'Frage?' });

    expect(result.success).toBe(false);
    expect(result.error).toContain('Validierungsfehler');
  });
});