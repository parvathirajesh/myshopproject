from django.shortcuts import render
from django.views import View

from shop.models import Product
from django.db.models import Q

# Create your views here.

class SearchView(View):
    def get(self, request):
        # print(request.GET)
        query = request.GET['q']
        print(query)  # search keyword
        p = Product.objects.filter(Q(name__icontains=query) |
                                Q(description__icontains=query) |
                                Q(price__icontains=query))
        context = {'product': p}

        return render(request, 'search.html', context)
