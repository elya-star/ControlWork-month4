from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic
from . import models, forms

class RegisterView(generic.FormView):
    template_name = 'register.html'
    form_class = forms.RegisterForm
    success_url = reverse_lazy('cineboard:movie_list')
    
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)

class CustomLoginView(generic.FormView):
    template_name = 'login.html'
    form_class = forms.LoginForm
    success_url = reverse_lazy('cineboard:movie_list')
    
    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return super().form_valid(form)

class MovieListView(generic.ListView):
    model = models.Movie
    template_name = 'movie_list.html'
    context_object_name = 'movies'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
     
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(title__icontains=search_query)
        
        genre_slug = self.request.GET.get('genre', '')
        if genre_slug:
            queryset = queryset.filter(genre__slug=genre_slug)
        
        return queryset.order_by('-rating', 'title')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = models.Genre.objects.all()
        context['current_genre'] = self.request.GET.get('genre', '')
        context['search_query'] = self.request.GET.get('search', '')
        return context

class MovieDetailView(generic.DetailView):
    model = models.Movie
    template_name = 'movie_detail.html'
    context_object_name = 'movie'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.all()
        if self.request.user.is_authenticated:
            context['comment_form'] = forms.CommentForm()
        return context
    
    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('cineboard:login')
        
        self.object = self.get_object()
        form = forms.CommentForm(request.POST)
        
        if form.is_valid():
            comment = form.save(commit=False)
            comment.movie = self.object
            comment.user = request.user
            comment.save()
            return redirect('cineboard:movie_detail', pk=self.object.pk)
        
        context = self.get_context_data()
        context['comment_form'] = form
        return self.render_to_response(context)

class MovieCreateView(LoginRequiredMixin, generic.CreateView):
    model = models.Movie
    form_class = forms.MovieForm
    template_name = 'movie_form.html'
    success_url = reverse_lazy('cineboard:movie_list')

class MovieUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = models.Movie
    form_class = forms.MovieForm
    template_name = 'movie_form.html'
    success_url = reverse_lazy('cineboard:movie_list')

class MovieDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = models.Movie
    template_name = 'movie_confirm_delete.html'
    success_url = reverse_lazy('cineboard:movie_list')

def logout_view(request):
    logout(request)
    return redirect('cineboard:login')

# Create your views here.
