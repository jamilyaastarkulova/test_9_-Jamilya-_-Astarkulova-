import json
from http import HTTPStatus

from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from api.serializers import FileSerializer
from webapp.models import File


class FileView(APIView):
    def get(self, request, pk=None, *args, **kwargs):
        if pk is not None:
            file = get_object_or_404(File, pk=pk)
            serializer = FileSerializer(file)
            return Response(serializer.data, status=HTTPStatus.OK)
        files = File.objects.all()
        serializer = FileSerializer(files, many=True)
        return Response(serializer.data, status=HTTPStatus.OK)

    def post(self, request, *args, **kwargs):
        serializer = FileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author_id=1)
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def put(self, request, pk, *args, **kwargs):
        file = get_object_or_404(File, pk=pk)
        data = {
            "title": request.data.get("title", file.title),
            "file": request.data.get("file", file.file),
        }
        serializer = FileSerializer(file, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTPStatus.OK)
        return Response(serializer.errors, status=HTTPStatus.BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        file = get_object_or_404(File, pk=pk)
        file_pk = file.pk
        file.delete()
        return Response({"pk": file_pk}, status=HTTPStatus.NO_CONTENT)