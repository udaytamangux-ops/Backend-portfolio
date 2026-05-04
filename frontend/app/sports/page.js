import Link from 'next/link';
import { getSports } from '../../lib/api';
export default async function SportsPage(){
 const sports=await getSports();
 return <main style={{padding:20}}><h1>Sports</h1><ul>{sports.map(s=><li key={s.id}><Link href={`/sports/${s.id}`}>{s.name}</Link></li>)}</ul></main>
}
