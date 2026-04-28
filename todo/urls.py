from django.urls import path
from todo.views import (
    index,
    TagsListView,
)


urlpatterns = [
    path("", index, name="index"),
    path(
        "/tags/",
        TagsListView.as_view(),
        name="tags-list"
    )
]

app_name = "todo"