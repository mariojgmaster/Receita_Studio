export type Box={x:number;y:number;w:number;h:number;rotation?:number;z?:number;opacity?:number;locked?:boolean};
export type Element=Box&{id:string;type:'text'|'rect';text?:string;color:string;fontSize?:number};
export type Asset={id:string;file:string;title:string;source:string;author?:string;license?:string;sourceUrl?:string};
export type Page={scene?:unknown;id:string;type:string;title:string;category?:string;layout?:string;image?:string;position?:number;zoom?:number;ingredients?:string[];steps?:string[];yield?:string;time?:string;tip?:string;subtitle?:string;text?:string;mealIds?:string[];free?:Record<string,Box>;design?:Record<string,string|number>;elements?:Element[]};
export type Meal={id:string;title:string;main:string;sides:string[];dessert:string;note?:string};
export type Book={id:string;title:string;pages:Page[];assets:Asset[];meals:Meal[];theme:Record<string,string|boolean>;format:{preset:string;width:number;height:number};exportOptions?:Record<string,unknown>};
export type Stock={provider:string;id:string;title:string;thumb:string;author:string;license:string;sourceUrl:string;width?:number;height?:number};
export type Provider={id:string;configured:boolean;variable?:string};
export async function api<T>(url:string,method='GET',data?:unknown):Promise<T>{const r=await fetch(url,{method,headers:data===undefined?{}:{'Content-Type':'application/json'},body:data===undefined?undefined:JSON.stringify(data)});if(!r.ok){let e;try{e=(await r.json()).error}catch{}throw new Error(e||`HTTP ${r.status}`)}return (r.headers.get('content-type')?.includes('application/json')?await r.json():await r.blob()) as T}
export function download(blob:Blob,name:string){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)}
export const uid=()=>crypto.randomUUID();export const copy=<T,>(v:T):T=>structuredClone(v);
