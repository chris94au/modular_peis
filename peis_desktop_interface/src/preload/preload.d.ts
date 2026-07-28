import { ResearchRequest, ResearchResponse } from '../shared/dtos';

declare global {
  interface Window {
    peisAPI: {
      queryResearch: (request: ResearchRequest) => Promise<ResearchResponse>;
      openExternal: (url: string) => Promise<void>;
    };
  }
}

export {};