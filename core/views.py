# core/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria,Proveedor
from .forms import ProductoForm, CategoriaForm,ProveedorForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login,logout, authenticate
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib import messages
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, "productos/index.html", {"productos": productos})
def ver_producto(request,slug):
    producto=get_object_or_404(Producto,slug=slug)
    return render(request,'productos/detalle_producto.html',{'producto':producto})
@login_required
def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("productos:productos")
    else:
        form = ProductoForm()
    return render(request, "productos/form.html", {"form": form})
@login_required
def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    form = ProductoForm(request.POST or None, instance=producto)
    if form.is_valid():
        form.save()
        return redirect("productos:productos")
    return render(request, "productos/form.html", {"form": form})
@staff_member_required
def eliminar_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    producto.delete()
    return redirect("productos:productos")
def login_view(request):
    if request.user.is_authenticated:
        return redirect(to='productos:productos')
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Login exitoso. Bienvenido {request.user}! ")
            return redirect("productos:productos")
        else:
            messages.error(request, "Credenciales inválidas.")
    else:
        form = AuthenticationForm()
    return render(request, "productos/login.html", {"form": form})
def register_view(request):
    if request.user.is_authenticated:
        return redirect(to='productos:productos')
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # opcional: loguear automáticamente después de registrarse
            messages.success(request, "Registro exitoso. Bienvenido!")
            return redirect("productos:productos")
        else:
            messages.error(request, "Corrige los errores del formulario.")
    else:
        form = UserCreationForm()
    return render(request, "productos/register.html", {"form": form})
@login_required  
def Cerrarsesion(request):
    logout(request)
    return redirect('productos:productos')

#Categorias
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, "categorias/index.html", {"categorias": categorias})
@login_required
def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("productos:categorias")
    else:
        form = CategoriaForm()
    return render(request, "categorias/form.html", {"form": form})
@login_required
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if form.is_valid():
        form.save()
        return redirect("productos:categorias")
    return render(request, "categorias/form.html", {"form": form})
@staff_member_required
def eliminar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    categoria.delete()
    return redirect("productos:categorias")
#proveedores
def lista_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, "proveedores/index.html", {"proveedores": proveedores})
@login_required
def crear_proveedor(request):
    if request.method == "POST":
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("productos:proveedores")
    else:
        form = ProveedorForm()
    return render(request, "proveedores/form.html", {"form": form})
@login_required
def editar_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, pk=proveedor_id)
    form = ProveedorForm(request.POST or None, instance=proveedor)
    if form.is_valid():
        form.save()
        return redirect("productos:proveedores")
    return render(request, "proveedores/form.html", {"form": form})
@staff_member_required
def eliminar_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, pk=proveedor_id)
    proveedor.delete()
    return redirect("productos:proveedores")