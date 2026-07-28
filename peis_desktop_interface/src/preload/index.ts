import { contextBridge, ipcRenderer } from 'electron';
import { ZodSchema } from 'zod';
import { GetClaimRequest, GetClaimResponse, GetClaimResponseSchema } from '../shared/schemas/peis.schema';

const TIMEOUT_MS = 10000; // 10 Sekunden Timeout, um hängende UI-Zustände zu verhindern

function invokeWithTimeout<TReq, TRes>(
  channel: string,
  payload: TReq,
  responseSchema: ZodSchema<TRes>
): Promise<TRes> {
  return new Promise((resolve, reject) => {
    let isTimedOut = false;

    const timer = setTimeout(() => {
      isTimedOut = true;
      reject(new Error(`IPC-Aufruf '${channel}' hat das Zeitlimit von ${TIMEOUT_MS}ms überschritten.`));
    }, TIMEOUT_MS);

    ipcRenderer.invoke(channel, payload)
      .then((rawResponse: unknown) => {
        if (isTimedOut) return;
        clearTimeout(timer);

        // Validierung der Antwort im Preload zur Wahrung der Typsicherheit
        const validationResult = responseSchema.safeParse(rawResponse);
        if (!validationResult.success) {
          reject(new Error(`Ungültige Antwortstruktur von Main-Prozess auf '${channel}': ${validationResult.error.message}`));
          return;
        }

        resolve(validationResult.data);
      })
      .catch((err: unknown) => {
        if (isTimedOut) return;
        clearTimeout(timer);
        reject(err instanceof Error ? err : new Error(String(err)));
      });
  });
}

const peisAPI = {
  getClaim: async (request: GetClaimRequest): Promise<GetClaimResponse> => {
    return invokeWithTimeout('get-claim', request, GetClaimResponseSchema);
  },
};

// Sichere Exponierung über die Context Bridge (keine rohen IPC-Objekte)
if (process.contextIsolated) {
  try {
    contextBridge.exposeInMainWorld('peisAPI', peisAPI);
  } catch (error) {
    console.error('Fehler beim Exponieren von peisAPI über contextBridge:', error);
  }
} else {
  (window as unknown as { peisAPI: typeof peisAPI }).peisAPI = peisAPI;
}

export type PeisAPI = typeof peisAPI;