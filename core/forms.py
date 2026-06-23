# core/forms.py
from django import forms
from .models import Producto, Categoria,Proveedor

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = "__all__"

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre"]
class ProveedorForm(forms.ModelForm):
    class Meta:
        model=Proveedor
        fields="__all__"
