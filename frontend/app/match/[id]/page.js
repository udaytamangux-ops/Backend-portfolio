import { getMatches, getStreams } from '../../../lib/api';

export default async function MatchDetail({ params }) {
  const matches = await getMatches('all');
  const match = matches.find((m) => m.id === params.id);
  if (!match) return <main style={{padding:20}}>Match not found.</main>;
  const source = match.sources[0];
  const streams = await getStreams(source.source, source.id);
  const stream = streams[0];
  return <main style={{padding:20}}>
    <h1>{match.title}</h1>
    <p>{new Date(match.date).toLocaleString()}</p>
    {stream ? <iframe src={stream.embedUrl} width="100%" height="500" allowFullScreen /> : <p>No streams found.</p>}
  </main>;
}
