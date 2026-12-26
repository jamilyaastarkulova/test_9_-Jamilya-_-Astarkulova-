from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, SAFE_METHODS, IsAuthenticatedOrReadOnly

from webapp.models import Article
from api_v2.serializers import ArticleSerializer

class ArticleViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    # def get_permissions(self):
    #     if self.request.method in SAFE_METHODS:
    #         return []
    #
    #     return super().get_permissions()

