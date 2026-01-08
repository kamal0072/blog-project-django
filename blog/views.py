from django.shortcuts import render
from .models import Blog
from django.core.paginator import Paginator
from django.http import HttpResponse

# Create your views here
def blog_list(request):
    query = request.GET.get('news')
    title = 'Blog List'
    if query == None:
        blog = Blog.objects.all().order_by('id')
        paginator = Paginator(blog, 3)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        query = ''
        return render(request, 'blog/blog_list.html', {'page_obj': page_obj, 'title': title})
    blog = Blog.objects.all().order_by('id').filter(title__icontains=query)
    total_records = blog.count()
    print("Found news Pages - " ,total_records)
    paginator = Paginator(blog, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/blog_list.html', {'page_obj': page_obj, 'title': title, "total_records" : total_records})

def get_sinlgleNewsPage(request, blog_id):
    try:
        blog = Blog.objects.get(id = blog_id)
    except Blog.DoesNotExist as err:
        return HttpResponse(f"Blog with id {id} does not exist")
    return render(request, 'blog/blog_search.html', {'blog' : blog, 'title' : "Blog Detail"})

# views for filter the news
def handle_filter(request):
    query = request.GET.get('news')
    print(query)
    blog = Blog.objects.all().order_by('id').filter(title__icontains=query)
    return render(request, 'blog/blog_filter.html', {'blog' : blog})