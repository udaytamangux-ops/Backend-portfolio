from django.urls import path
from . import views

urlpatterns = [
    path('sports', views.sports),
    path('matches/<str:sport>', views.matches_by_sport),
    path('matches/<str:sport>/popular', views.matches_by_sport_popular),
    path('matches/all', views.all_matches),
    path('matches/all/popular', views.all_matches_popular),
    path('matches/all-today', views.all_today),
    path('matches/all-today/popular', views.all_today_popular),
    path('matches/live', views.live_matches),
    path('matches/live/popular', views.live_matches_popular),
    path('stream/<str:source>/<str:match_id>', views.streams),
    path('images/badge/<str:badge_id>.webp', views.image_stub),
    path('images/poster/<str:home_badge>/<str:away_badge>.webp', views.image_stub),
    path('images/proxy/<path:poster>.webp', views.image_stub),
]
