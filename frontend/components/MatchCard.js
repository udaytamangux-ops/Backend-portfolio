import Link from 'next/link';
export default function MatchCard({match}){
  return <div style={{border:'1px solid #333',padding:12,borderRadius:8}}>
    <h3>{match.title}</h3><p>{new Date(match.date).toLocaleString()}</p>
    <p>{match.category} {match.popular ? '🔥' : ''}</p>
    <Link href={`/match/${match.id}`}>Watch</Link>
  </div>
}
