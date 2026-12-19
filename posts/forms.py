from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario basado en el modelo Post: Django arma los campos solo."""

    class Meta:
        model = Post
        fields = ["titulo", "contenido", "autor", "estado", "imagen"]
        widgets = {
            "contenido": forms.Textarea(attrs={"rows": 8}),
        }
