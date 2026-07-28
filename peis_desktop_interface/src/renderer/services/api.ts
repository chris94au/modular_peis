import {
 ResearchRequest,
 ResearchResponse
} from '../../shared/dtos';



export async function requestResearchReport(
 request: ResearchRequest
): Promise<ResearchResponse> {


 return window.peisAPI.queryResearch(
   request
 );

}



export async function openExternalUrl(
 url:string
):Promise<void>{

 await window.peisAPI.openExternal(url);

}