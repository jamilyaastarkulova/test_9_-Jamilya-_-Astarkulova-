import json
import os
from http import HTTPStatus
from urllib.parse import urlencode

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionDenied, PermissionRequiredMixin
from django.db.models import Q
from django.http import JsonResponse, HttpResponse, HttpResponseNotAllowed, FileResponse, Http404
from django.urls import reverse, reverse_lazy
from django.views import View
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from webapp.forms import FileForm, SimpleSearchForm
from webapp.models import File


class DownloadFile(View):
    def get(self, request, pk, *args, **kwargs):
        file = get_object_or_404(File, pk=pk)
        is_owner = request.user.is_authenticated and file.author_id == request.user.id
        if not file.file:
            raise Http404()
        if file.access != "general" and not is_owner:
            raise PermissionDenied("Нет доступа к файлу")
        return FileResponse(file.file.open("rb"), as_attachment=True)


class IndexView(ListView):
    template_name = 'file/index.html'
    context_object_name = 'files'
    model = File
    paginate_by = 10
    paginate_orphans = 0

    def get_search_form(self):
        return SimpleSearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']
        return None

    def get(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, *args, **kwargs):
        title = super().get_context_data(*args, **kwargs)
        title['form'] = self.form
        if self.search_value:
            title['query'] = urlencode({'search': self.search_value})
            title['search'] = self.search_value
        return title

    def get_queryset(self):
        queryset = super().get_queryset().filter(access="general")
        if self.search_value:
            query = Q(title__icontains=self.search_value)
            queryset = queryset.filter(query)
        return queryset

class OrderingDown(IndexView):
    ordering = ['-created_at']

class OrderingUp(IndexView):
    ordering = ['created_at']

class FileView(DetailView):
    template_name = 'file/view.html'
    model = File

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context

    def get_queryset(self):
        queryset = super().get_queryset().select_related("author")
        if self.request.user.is_authenticated:
            return queryset.filter(Q(access="general") | Q(author=self.request.user))
        return queryset.filter(access="general")

class FileCreateView(CreateView):
    template_name = 'file/create.html'
    model = File
    form_class = FileForm

    def form_valid(self, form):
        if self.request.user.is_authenticated:
            form.instance.author = self.request.user
        else:
            form.instance.author = None
            form.instance.access = "general"
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def get_success_url(self):
        return reverse('webapp:file_view', kwargs={'pk': self.object.pk})


class FileUpdateView(PermissionRequiredMixin, UpdateView):
    template_name = 'file/update.html'
    model = File
    form_class = FileForm
    permission_required = 'webapp.change_file'

    def has_permission(self):
        return super().has_permission() or self.get_object().author == self.request.user

    def get_success_url(self):
        return reverse('webapp:file_view', kwargs={'pk': self.object.pk})

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

class FileDeleteView(PermissionRequiredMixin, DeleteView):
    template_name = 'file/delete.html'
    model = File
    success_url = reverse_lazy('webapp:file_list')
    permission_required = 'webapp.delete_file'


class TestView(View):
    def get(self, request, *args, **kwargs):
        answer = {'test': 123, 'qwe': 'Text'}

        print(args)
        print(kwargs)
        print(self.request.user)
        if self.request.body:
            print(self.request.body)
            answer['body'] = json.loads(self.request.body)
        return JsonResponse(answer)

    def post(self, request, *args, **kwargs):
        answer = {'test': 123, 'qwe': 'Text'}

        print(args)
        print(kwargs)
        print(self.request.user)
        if self.request.body:
            print(self.request.body)
            answer['body'] = json.loads(self.request.body)
        return JsonResponse(answer)


@ensure_csrf_cookie
def get_token_view(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse()
    return HttpResponseNotAllowed('Only GET request are allowed')


class FileApiView(View):
    def get(self, request, *args, **kwargs):
        fields = ('id', 'title', 'file', 'author', 'created_at', 'updated_at')
        files = File.objects.values(*fields)
        return JsonResponse(list(files), safe=False)

    def post(self, request, *args, **kwargs):
        if request.body:
            data = json.loads(request.body)
            file = File.objects.create(**data)
            data['id'] = file.id
            return JsonResponse(data, status=HTTPStatus.CREATED)
        else:
            return JsonResponse({'error': 'No data provided'}, status=HTTPStatus.BAD_REQUEST)
