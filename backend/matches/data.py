from datetime import datetime, timedelta, timezone

now = datetime.now(timezone.utc)

SPORTS = [
    {'id': 'football', 'name': 'Football'},
    {'id': 'basketball', 'name': 'Basketball'},
    {'id': 'tennis', 'name': 'Tennis'},
]

MATCHES = [
    {
        'id': 'm1', 'title': 'Lions vs Hawks', 'category': 'football',
        'date': int((now + timedelta(hours=2)).timestamp() * 1000),
        'poster': 'lions-hawks', 'popular': True,
        'teams': {
            'home': {'name': 'Lions', 'badge': 'lions'},
            'away': {'name': 'Hawks', 'badge': 'hawks'},
        },
        'sources': [{'source': 'alpha', 'id': 'a1001'}, {'source': 'bravo', 'id': 'b1001'}],
    },
    {
        'id': 'm2', 'title': 'Sharks vs Bulls', 'category': 'basketball',
        'date': int((now + timedelta(days=1)).timestamp() * 1000),
        'poster': 'sharks-bulls', 'popular': False,
        'teams': {
            'home': {'name': 'Sharks', 'badge': 'sharks'},
            'away': {'name': 'Bulls', 'badge': 'bulls'},
        },
        'sources': [{'source': 'charlie', 'id': 'c2002'}, {'source': 'delta', 'id': 'd2002'}],
    },
]

STREAMS = {
    'alpha': {'a1001': [{'id': 's1', 'streamNo': 1, 'language': 'English', 'hd': True, 'embedUrl': 'https://example.com/embed/alpha/a1001/1', 'source': 'alpha'}]},
    'bravo': {'b1001': [{'id': 's2', 'streamNo': 1, 'language': 'Spanish', 'hd': False, 'embedUrl': 'https://example.com/embed/bravo/b1001/1', 'source': 'bravo'}]},
    'charlie': {'c2002': [{'id': 's3', 'streamNo': 1, 'language': 'English', 'hd': True, 'embedUrl': 'https://example.com/embed/charlie/c2002/1', 'source': 'charlie'}]},
    'delta': {'d2002': [{'id': 's4', 'streamNo': 1, 'language': 'French', 'hd': True, 'embedUrl': 'https://example.com/embed/delta/d2002/1', 'source': 'delta'}]},
}
