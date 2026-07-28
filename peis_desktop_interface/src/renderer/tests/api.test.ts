import { describe, it, expect, vi, beforeEach } from 'vitest';
import { requestResearchReport, openExternalUrl } from '../services/api';

describe('API Service Tests', () => {
  const mockQueryResearch = vi.fn();
  const mockOpenExternal = vi.fn();

  beforeEach(() => {
    vi.clearAllMocks();
    (window as any).peisAPI = {
      queryResearch: mockQueryResearch,
      openExternal: mockOpenExternal,
    };
  });

  it('should call queryResearch via bridge with correct request DTO', async () => {
    const mockResponse = { success: true, data: { id: '1', question: 'Test?', summary: 'Summary', claims: [], evidence: [], sources: [], uncertainties: [] } };
    mockQueryResearch.mockResolvedValueOnce(mockResponse);

    const result = await requestResearchReport({ question: 'Test?' });

    expect(mockQueryResearch).toHaveBeenCalledWith({ question: 'Test?' });
    expect(result).toEqual(mockResponse);
  });

  it('should trigger openExternal through bridge securely', async () => {
    await openExternalUrl('https://example.com');
    expect(mockOpenExternal).toHaveBeenCalledWith('https://example.com');
  });
});