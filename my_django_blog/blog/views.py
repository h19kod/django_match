from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Match


def home(request):
    match_list = Match.objects.all()
    paginator = Paginator(match_list, 10)
    page_number = request.GET.get('page', 1)
    matches = paginator.get_page(page_number)

    context = {
        'matches': matches,
        'total_matches': match_list.count(),
    }
    return render(request, 'blog/home.html', context)