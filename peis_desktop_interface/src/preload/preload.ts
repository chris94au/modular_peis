import { contextBridge, ipcRenderer } from 'electron';
import { ResearchRequest, ResearchResponse } from '../shared/dtos';

contextBridge.exposeInMainWorld('peisAPI', {
  queryResearch: (request: ResearchRequest): Promise<ResearchResponse> =>
    ipcRenderer.invoke('peis:query-research', request),
  openExternal: (url: string): Promise<void> =>
    ipcRenderer.invoke('peis:open-external', url),
});