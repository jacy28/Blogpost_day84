from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post

# Create your views here.
def post_list(request):
    search_query=request.GET.get('q', '')
    category_filter=request.GET.get('category','')

    posts=Post.objects.all()

    #seach filter
    if search_query:
        posts=posts.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    if category_filter:
        posts=posts.filter(category__iexact=category_filter)

    # Get all distinct categories for the filter dropdown
    categories = Post.objects.values_list('category', flat=True).distinct()

    paginator=Paginator(posts, 5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)

    context={
        'page_obj':page_obj,
        'search_query':search_query,
        'category_filter':category_filter,
        'categories':categories,
    }

    return render(request, 'blogs/post_list.html', context)