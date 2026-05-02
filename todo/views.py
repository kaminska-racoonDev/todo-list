from django.shortcuts import get_object_or_404, redirect
from django.views import generic
from todo.models import Tag, Task
from django.urls import reverse_lazy
from todo.forms import (
    TagForm,
    TaskForm,
)


class TaskListView(generic.ListView):
    model = Task
    paginate_by = 3
    ordering = ['-created_at']
    template_name = 'todo/index.html'


class ToggleTaskStatusView(generic.View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.status = not task.status
        task.save()
        return redirect('todo:index')


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy('todo:index')


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy('todo:index')


class TaskDeleteView(generic.DeleteView):
    model = Task
    success_url = reverse_lazy('todo:index')


class TagsListView(generic.ListView):
    model = Tag
    context_object_name = 'tag_list'
    template_name = 'todo/tag_list.html'
    paginate_by = 7


class TagCreateView(generic.CreateView):
    model = Tag
    form_class = TagForm
    success_url = reverse_lazy('todo:tags-list')


class TagUpdateView(generic.UpdateView):
    model = Tag
    form_class = TagForm
    success_url = reverse_lazy('todo:tags-list')


class TagDeleteView(generic.DeleteView):
    model = Tag
    success_url = reverse_lazy('todo:tags-list')
