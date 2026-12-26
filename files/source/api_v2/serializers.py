from rest_framework import serializers

from webapp.models import File

class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = ('id', 'title', 'file', 'author_id', 'created_at', 'updated_at')

