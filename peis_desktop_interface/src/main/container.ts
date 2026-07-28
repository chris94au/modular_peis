import { IApplicationService, PEISHttpClientAdapter } from './services/ApplicationServiceAdapter';

export interface DIContainer {
  applicationService: IApplicationService;
}

export function createContainer(): DIContainer {
  const backendUrl = process.env.PEIS_BACKEND_URL || 'http://localhost:8000/api/v1/research';
  return {
    applicationService: new PEISHttpClientAdapter(backendUrl),
  };
}