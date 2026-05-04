const API_BASE = process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000/api';
export async function getSports(){ const r=await fetch(`${API_BASE}/sports`,{cache:'no-store'}); return r.json(); }
export async function getMatches(path='all'){ const r=await fetch(`${API_BASE}/matches/${path}`,{cache:'no-store'}); return r.json(); }
export async function getStreams(source,id){ const r=await fetch(`${API_BASE}/stream/${source}/${id}`,{cache:'no-store'}); return r.json(); }
