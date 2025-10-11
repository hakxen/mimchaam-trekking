from django.shortcuts import render, get_object_or_404
# from rest_framework import viewsets
from .models import Trek, Region, TrekImage

# Create your views here.

def home(request):
    """View of the homepage"""
    # Get all regions from database
    try:
        regions = Region.objects.all()
    except:
        regions = [
            {'id': 1, 'name': 'Annapurna'},
            {'id': 2, 'name': 'Everest'},
            {'id': 3, 'name': 'Langtang'},
        ]

    context = {
        'regions': regions,
        'page_title': 'Mimchaam Trekking Adventures'
    }

    return render(request, 'treks/home.html', context)

def region_list(request):
    regions = Region.objects.all()    # Works after you add real data
    context = {'regions': regions}
    return render(request, 'treks/region_list.html', {'regions': regions})

def region_detail(request, region_id):
    """view for a specific region page"""
    # get the specific region and its treks
    region = Region.objects.get(id=region_id)
    treks_in_region = Trek.objects.filter(region=region)

    context = {
        'region': region,
        'treks': treks_in_region
    }

    return render(request, 'treks/region_detail.html', context)

def trek_detail(request, trek_id):
    """view for a specific trek page"""
    trek = get_object_or_404(Trek, id=trek_id)

    context = {
        'trek': trek
    }

    return render(request, 'treks/trek_detail.html', context)

def gallery(request):
    images = TrekImage.objects.all()
    context = {'images': images}
    return render(request, 'treks/gallery.html', context)

def about(request):
    return render(request, 'treks/about.html')

def contact(request):
    return render(request, 'treks/contact.html')