from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.Form):
    name = forms.CharField(label="Имя", max_length=100)
    email = forms.EmailField(label="Email")
    message = forms.CharField(label="Сообщение", widget=forms.Textarea)


class PostForm(forms.ModelForm):
    class Meta:
        from .models import Post
        model = Post
        fields = ['title', 'author', 'content']

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise ValidationError("Заголовок должен быть не короче 5 символов.")
        return title

