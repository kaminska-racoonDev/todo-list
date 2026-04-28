from django.shortcuts import render
from django.views import generic
from todo.models import Tag, Task

# Create your views here.
def index(request):
    context = {}
    return render(request, "todo/index.html", context=context)


class TagsListView(generic.ListView):
    model = Tag
    context_object_name = "tags_list"
    template_name = "todo/tag_list.html"
    paginate_by = 7
