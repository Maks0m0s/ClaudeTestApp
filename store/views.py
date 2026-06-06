from django.shortcuts import render, get_object_or_404
from .models import Category, Jersey

def home(request):
    categories = Category.objects.all()
    featured = Jersey.objects.filter(is_featured=True)
    return render(request, 'store/home.html', {'categories': categories, 'featured': featured})

def category(request, slug):
    cat = get_object_or_404(Category, slug=slug)
    jerseys = cat.jerseys.all()
    return render(request, 'store/category.html', {'category': cat, 'jerseys': jerseys})

def jersey_detail(request, slug):
    jersey = get_object_or_404(Jersey, slug=slug)
    related = Jersey.objects.filter(category=jersey.category).exclude(id=jersey.id)[:3]
    return render(request, 'store/jersey_detail.html', {'jersey': jersey, 'related': related})
