from rest_framework import serializers

from webapp.models import Article


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ('id', 'title', 'content', 'status', 'author_id', 'created_at', 'updated_at')
        read_only_fields = ('status',)
