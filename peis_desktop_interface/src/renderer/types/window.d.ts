import { ResearchRequest, ResearchResponse } from '../shared/dtos';

export {};

declare global {
  interface Window {
    peisAPI: {
      /**
       * Führt eine PEIS Forschungsanfrage über den Electron IPC-Bridge aus.
       */
      queryResearch(
        request: ResearchRequest
      ): Promise<ResearchResponse>;

      /**
       * Öffnet eine externe URL über den sicheren Electron Main-Prozess.
       */
      openExternal(
        url: string
      ): Promise<void>;
    };
  }
}