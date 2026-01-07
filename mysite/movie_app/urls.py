from django.urls import path, include
from rest_framework import routers

from .views import(UserProfileViewSet, DirectorListViewSet, DirectorDetailViewSet, GenreViewSet,
                   CountryViewSet, MovieListViewSet, MovieDetailViewSet, MovieMomentsViewSet, MovieLanguageViewSet,
                   ReviewListViewSet, ReviewDetailViewSet, FavoriteViewSet, FavoriteItemViewSet, ActorListViewSet, ActorDetailViewSet)

router = routers.DefaultRouter()
router.register('user_profile', UserProfileViewSet, basename='user_profile')
router.register('genre', GenreViewSet, basename='genre')
router.register('country', CountryViewSet, basename='country')
router.register('movie_moments', MovieMomentsViewSet, basename='movie_moments')
router.register('movie_language', MovieLanguageViewSet, basename='movie_language')
router.register('favorite', FavoriteViewSet, basename='favorite')
router.register('favorite_item', FavoriteItemViewSet, basename='favorite_item')


urlpatterns = [
    path('',include(router.urls)),
    path('movie/', MovieListViewSet.as_view(), name='movie_list'),
    path('movie/<int:pk/', MovieDetailViewSet.as_view(), name='movie_detail'),

    path('director/', DirectorListViewSet.as_view(), name='director_list'),
    path('director/<int:pk/', DirectorDetailViewSet.as_view(), name='director_detail'),

    path('actor/', ActorListViewSet.as_view(), name='actor_list'),
    path('actor/<int:pk/', ActorDetailViewSet.as_view(), name='actor_detail'),

    path('review/', ReviewListViewSet.as_view(), name='review_list'),
    path('review/<int:pk/', ReviewDetailViewSet.as_view(), name='review_detail'),
]