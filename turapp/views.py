from django.shortcuts import render
from .models import Tour
from django.db.models import Q

def home(request):
    search_query = request.GET.get('search', '').strip()
    level_filter = request.GET.get('level', '')
    sort_param = request.GET.get('sort', '')
    
    tours = Tour.objects.all()
    
    if search_query:
        tours = tours.filter(
            Q(title__icontains=search_query) |
            Q(country__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    

    if level_filter:
        tours = tours.filter(level=level_filter)
    

    if sort_param:
        if sort_param == 'price_asc':
            tours = tours.order_by('price')
        elif sort_param == 'price_desc':
            tours = tours.order_by('-price')
        elif sort_param == 'duration_asc':
            tours = tours.order_by('duration')
        elif sort_param == 'duration_desc':
            tours = tours.order_by('-duration')
    
    context = {
        'tours': tours,
        'search_query': search_query,
        'level_filter': level_filter,
        'sort_param': sort_param,
    }
    
    return render(request, 'turapp/home.html', context)

def korea_tour(request):
    """Страница с туром в Южную Корею"""
    return render(request, 'turapp/korea_tour.html') 