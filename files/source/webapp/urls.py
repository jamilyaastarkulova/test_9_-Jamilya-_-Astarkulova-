from django.urls import path
from webapp.views import IndexView, DownloadFile, OrderingDown, OrderingUp, FileCreateView, FileView, FileUpdateView, FileDeleteView
from webapp.views.file_views import TestView, get_token_view, FileApiView

app_name = 'webapp'

urlpatterns = [
    path('', IndexView.as_view(), name='file_list'),
    path('file/add/', FileCreateView.as_view(), name='file_create'),
    path('file/<int:pk>/', FileView.as_view(), name='file_view'),
    path('file/<int:pk>/update/', FileUpdateView.as_view(), name='file_update'),
    path('file/<int:pk>/delete/', FileDeleteView.as_view(), name='file_delete'),
    path('file/<int:pk>/test/', TestView.as_view(), name='test'),
    path('get-token/', get_token_view, name='get_token'),
    path('order/up/', OrderingUp.as_view(), name='order_up'),
    path('order/down/', OrderingDown.as_view(), name='order_down'),
    path('file/<int:pk>/download/', DownloadFile.as_view(), name='download'),

    path('files/', FileApiView.as_view(), name='file_api')
]
