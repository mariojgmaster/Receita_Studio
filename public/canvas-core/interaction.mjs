// Recognize two completed clicks on a stable scene ID, not transient DOM nodes.
// Screen-space tolerances remain constant at every zoom level.
export function clickSequence(previous, current, {delay=450,radius=6}={}) {
  if(!current || !current.id || !Number.isFinite(current.time) || !Number.isFinite(current.x) || !Number.isFinite(current.y)) return {previous:null,activate:null};
  if(previous && previous.id===current.id && current.time>=previous.time && current.time-previous.time<=delay && Math.hypot(current.x-previous.x,current.y-previous.y)<=radius) return {previous:null,activate:current.id};
  return {previous:current,activate:null};
}
export const isEditableText=n=>!!n&&n.kind==='text'&&!n.locks.content&&!['category','footer','pageNumber'].includes(n.role);
