import {
  ResearchRequest,
  ResearchResponse,
  ResearchReportViewDTOSchema
} from '../../shared/dtos';


export interface IApplicationService {

  executeResearch(
    request: ResearchRequest
  ): Promise<ResearchResponse>;

}


interface BackendClaim {
  id: string;
  statement: string;
  extraction_confidence?: number;
  extractionConfidence?: number;
}


interface BackendSource {
  id: string;
  name: string;
  url: string;
  source_type?: string;
  sourceType?: string;
}


interface BackendResearchResponse {
  id: string;
  question: string;
  summary: string;
  claims?: BackendClaim[];
  evidence?: unknown[];
  sources?: BackendSource[];
  uncertainties?: unknown[];
}


function mapBackendResponse(
  raw: unknown
): unknown {

  const response =
    raw as BackendResearchResponse;


  return {

    ...response,


    claims:
      response.claims?.map(
        (claim) => ({
          ...claim,

          extractionConfidence:
            claim.extractionConfidence ??
            claim.extraction_confidence
        })
      ),


    sources:
      response.sources?.map(
        (source) => ({
          ...source,

          sourceType:
            source.sourceType ??
            source.source_type
        })
      )

  };

}



export class PEISHttpClientAdapter
implements IApplicationService {


  constructor(
    private readonly backendUrl: string
  ) {}



  async executeResearch(
    request: ResearchRequest
  ): Promise<ResearchResponse> {


    try {


      const response =
        await fetch(
          this.backendUrl,
          {
            method: 'POST',

            headers: {
              'Content-Type': 'application/json'
            },

            body:
              JSON.stringify(request)

          }
        );



      if (!response.ok) {

        return {

          success: false,

          error:
            `Backend Fehler: ${response.status} ${response.statusText}`

        };

      }



      const raw: unknown =
        await response.json();



      const mapped =
        mapBackendResponse(raw);



      const parseResult =
        ResearchReportViewDTOSchema.safeParse(
          mapped
        );



      if (!parseResult.success) {

        return {

          success: false,

          error:
            `Validierungsfehler: ${
              parseResult.error.message
            }`

        };

      }



      return {

        success: true,

        data:
          parseResult.data

      };



    } catch(error: unknown) {


      return {

        success: false,

        error:
          error instanceof Error

            ? error.message

            : 'Unbekannter Kommunikationsfehler'

      };

    }

  }

}