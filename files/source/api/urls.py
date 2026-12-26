from django.urls import path, include

from api.views import ArticleView

urlpatterns = [
    path('articles/', ArticleView.as_view(), name='article-list'),
]