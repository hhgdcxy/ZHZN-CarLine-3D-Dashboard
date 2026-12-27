// The URL selects the opening view. The workshop is a drill-down from the campus.
export function entryView(hash){
  if(hash==='#assembly')return 'assembly'
  if(hash==='#studio')return 'studio'
  return 'campus'
}

export function backAction(s){
  if(s.clean)return 'clean'
  if(s.trace)return 'endTrace'
  if(s.campus===0)return null
  if(s.campus>0)return 'bird'
  if(s.explode)return 'extra'
  if(s.hub)return 'wheel'
  if(s.single||s.focus||s.layers||s.zone)return 'overview'
  return 'bird'
}
