import { ipcMain, shell } from 'electron';
import { IApplicationService } from '../services/ApplicationServiceAdapter';
import { ResearchRequest } from '../../shared/dtos';

export function registerIpcHandlers(
  appService: IApplicationService
): void {

  ipcMain.handle(
    'peis:query-research',
    async (_, request: ResearchRequest) => {
      return await appService.executeResearch(request);
    }
  );


  ipcMain.handle(
    'peis:open-external',
    async (_, url: string) => {

      if (
        url.startsWith('https://') ||
        url.startsWith('http://')
      ) {
        await shell.openExternal(url);
      }

    }
  );
}