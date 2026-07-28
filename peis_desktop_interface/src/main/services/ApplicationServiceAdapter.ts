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



export class PEISHttpClientAdapter
implements IApplicationService {


  constructor(
    private readonly backendUrl: string
  ) {}



  async executeResearch(
    request: ResearchRequest
  ): Promise<ResearchResponse> {


    try {

      const response = await fetch(
        this.backendUrl,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(request)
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


      const parseResult =
        ResearchReportViewDTOSchema.safeParse(raw);


      if (!parseResult.success) {

        return {
          success:false,
          error:
            `Ungültige Backend Response: ${
              parseResult.error.message
            }`
        };

      }


      return {
        success:true,
        data:parseResult.data
      };


    } catch(error: unknown) {


      return {
        success:false,
        error:
          error instanceof Error
            ? error.message
            : 'Unbekannter Kommunikationsfehler'
      };

    }

  }

}