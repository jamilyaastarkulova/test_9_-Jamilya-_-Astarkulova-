import json
from http import HTTPStatus

from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from rest_framework.views import APIView
from rest_framework.response import Response


from api.serializers import ArticleSerializer
from webapp.models import Article


class ArticleView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

