from datetime import datetime, timezone
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .data import MATCHES, SPORTS, STREAMS

SOURCES = ['alpha','bravo','charlie','delta','echo','foxtrot','golf','hotel','intel']

def _apply_match_filters(sport=None, popular=False, live=False, today=False):
    items = MATCHES
    if sport and sport != 'all':
        items = [m for m in items if m['category'] == sport]
    if popular:
        items = [m for m in items if m['popular']]
    if today:
        now = datetime.now(timezone.utc)
        items = [m for m in items if datetime.fromtimestamp(m['date']/1000, timezone.utc).date() == now.date()]
    if live:
        now_ms = int(datetime.now(timezone.utc).timestamp() * 1000)
        window = 2 * 60 * 60 * 1000
        items = [m for m in items if abs(m['date'] - now_ms) <= window]
    return items

@api_view(['GET'])
def sports(request):
    return Response(SPORTS)

@api_view(['GET'])
def matches_by_sport(request, sport):
    return Response(_apply_match_filters(sport=sport))

@api_view(['GET'])
def matches_by_sport_popular(request, sport):
    return Response(_apply_match_filters(sport=sport, popular=True))

@api_view(['GET'])
def all_matches(request):
    return Response(_apply_match_filters(sport='all'))

@api_view(['GET'])
def all_matches_popular(request):
    return Response(_apply_match_filters(sport='all', popular=True))

@api_view(['GET'])
def all_today(request):
    return Response(_apply_match_filters(sport='all', today=True))

@api_view(['GET'])
def all_today_popular(request):
    return Response(_apply_match_filters(sport='all', today=True, popular=True))

@api_view(['GET'])
def live_matches(request):
    return Response(_apply_match_filters(sport='all', live=True))

@api_view(['GET'])
def live_matches_popular(request):
    return Response(_apply_match_filters(sport='all', live=True, popular=True))

@api_view(['GET'])
def streams(request, source, match_id):
    if source not in SOURCES:
        return Response({'detail': 'Unknown source'}, status=404)
    return Response(STREAMS.get(source, {}).get(match_id, []))

def image_stub(request, *args, **kwargs):
    return HttpResponse('image endpoint placeholder', content_type='text/plain')
