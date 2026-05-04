import MatchCard from '../../../components/MatchCard';
import { getMatches } from '../../../lib/api';
export default async function SportMatches({params}){
 const matches=await getMatches(params.sport);
 return <main style={{padding:20}}><h1>{params.sport} Matches</h1><div style={{display:'grid',gap:12}}>{matches.map(m=><MatchCard key={m.id} match={m}/>)}</div></main>
}
