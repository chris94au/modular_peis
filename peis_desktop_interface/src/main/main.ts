import { app, BrowserWindow, shell } from 'electron';
import * as path from 'path';
import { createContainer } from './container';
import { IApplicationService } from './services/ApplicationServiceAdapter';
import { registerIpcHandlers } from './ipc/handlers';

let mainWindow: BrowserWindow | null = null;
let appService: IApplicationService | null = null;


function createWindow(): void {
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,

    webPreferences: {
      preload: path.join(__dirname, '../preload/preload.js'),

      // Electron Security
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
    },
  });


  if (app.isPackaged) {
    void mainWindow.loadFile(
      path.join(__dirname, '../renderer/index.html')
    );
  } else {
    void mainWindow.loadURL(
      'http://localhost:5173'
    );
  }


  mainWindow.on('closed', () => {
    mainWindow = null;
  });
}


app.whenReady()
  .then(() => {

    // Composition Root
    const container = createContainer();
    appService = container.applicationService;


    if (!appService) {
      throw new Error(
        'ApplicationService konnte nicht initialisiert werden.'
      );
    }


    registerIpcHandlers(appService);


    createWindow();


    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) {
        createWindow();
      }
    });

  });


app.on(
  'window-all-closed',
  () => {
    if (process.platform !== 'darwin') {
      app.quit();
    }
  }
);


export async function openExternalSafe(
  url: string
): Promise<void> {

  try {

    const parsedUrl = new URL(url);

    if (
      parsedUrl.protocol === 'https:' ||
      parsedUrl.protocol === 'http:'
    ) {
      await shell.openExternal(parsedUrl.toString());
    }

  } catch {
    throw new Error(
      'Ungültige externe URL.'
    );
  }
}