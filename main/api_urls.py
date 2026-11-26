from django.urls import path
from main import api_views
from rest_framework.authtoken import views as authtoken_views

app_name = "api"
urlpatterns = [
    path("projects/", api_views.project_list, name="project-list"),
    path("projects/<uuid:project_id>/", api_views.project_detail, name="project-detail"),
    path("projects/<uuid:project_id>/star/", api_views.project_star, name="project-star"),

    path("musics/", api_views.music_list, name="music-list"),
    path("musics/<uuid:music_id>/", api_views.music_detail, name="music-detail"),
    path("musics/<uuid:music_id>/star/", api_views.music_star, name="music-star"),
    path("auth/token/", authtoken_views.obtain_auth_token, name="api_token_auth"),
    path("auth/logout/", api_views.api_logout, name="api_token_logout"),
    
]