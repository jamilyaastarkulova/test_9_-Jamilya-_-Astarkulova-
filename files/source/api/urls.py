from django.urls import path, include

from api.views import FileView

urlpatterns = [
    path('files/', FileView.as_view(), name='file-list'),
    path("files/<int:pk>/", FileView.as_view(), name='file-view'),
]