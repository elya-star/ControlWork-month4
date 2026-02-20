from django.urls import path
from . import views

app_name = 'cineboard'

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    path('', views.MovieListView.as_view(), name='movie_list'),
    path('movies/<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),
    path('movies/<int:pk>/delete/', views.MovieDeleteView.as_view(), name='movie_delete'),
    path('movies/<int:pk>/update/', views.MovieUpdateView.as_view(), name='movie_edit'),
    path('create_movie/', views.MovieCreateView.as_view(), name='movie_add'),
]