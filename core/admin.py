from django.contrib import admin

from .models import *
# Register your models here.
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre','categoria','proveedor','stock','precio')
    search_fields = ('nombre',)
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre','slug')
    search_fields = ('nombre',)
@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre','contacto','direccion')
    search_fields = ('nombre',)