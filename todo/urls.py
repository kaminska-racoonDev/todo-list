from django.urls import path
from todo.views import (
    TaskListView,
    TagsListView,
    TagCreateView,
    TagDeleteView,
    TagUpdateView,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
    ToggleTaskStatusView,
)


urlpatterns = [
    path(
        '',
        TaskListView.as_view(),
        name='index'
    ),
    path(
        'tasks/create/',
        TaskCreateView.as_view(),
        name='task-create'
    ),
    path(
        'tasks/<int:pk>/update/',
        TaskUpdateView.as_view(),
        name='task-update'
    ),
    path(
        'tasks/<int:pk>/delete/',
        TaskDeleteView.as_view(),
        name='task-delete'
    ),
    path(
        'tags/',
        TagsListView.as_view(),
        name='tags-list'
    ),
    path(
        'tags/create/',
        TagCreateView.as_view(),
        name='tag-create'
    ),
    path(
        'tags/<int:pk>/update/',
        TagUpdateView.as_view(),
        name='tag-update'
    ),
    path(
        'tags/<int:pk>/delete/',
        TagDeleteView.as_view(),
        name='tag-delete'
    ),
    path(
        'task/<int:pk>/toggle/',
        ToggleTaskStatusView.as_view(),
        name='task-toggle'
    ),
]

app_name = 'todo'
