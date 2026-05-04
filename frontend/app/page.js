import MatchCard from '../components/MatchCard';
import { getMatches } from '../lib/api';
export default async function Home(){
  const matches = await getMatches('all');
  return <main style={{padding:20}}><h1>Live Sports Streaming</h1><div style={{display:'grid',gap:12}}>{matches.map(m=><MatchCard key={m.id} match={m}/>)}</div></main>
}
