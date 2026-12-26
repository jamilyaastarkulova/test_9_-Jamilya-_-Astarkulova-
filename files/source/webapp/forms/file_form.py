from django import forms

from webapp.models import File


class FileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = ['title', 'file', "access"]

    def __init__(self, *args, **kwargs):
            self.user = kwargs.pop("user", None)
            super().__init__(*args, **kwargs)
            if not self.user or not self.user.is_authenticated:
                self.fields.pop("access", None)

    def clean_access(self):
            if not self.user or not self.user.is_authenticated:
                return "general"
            return self.cleaned_data.get("access", "general")
