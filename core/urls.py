from django.urls import path
from . import views
app_name='productos'
urlpatterns = [
    path('',views.lista_productos,name='productos'),
    path('productos/nuevo/',views.crear_producto,name='crear_producto'),
    path('productos/<slug:slug>/',views.ver_producto,name='ver_producto'),
    path('productos/<int:producto_id>/editar',views.editar_producto,name='editar_producto'),
    path('productos/<int:producto_id>/eliminar',views.eliminar_producto,name='eliminar_producto'),
    path('login/',views.login_view,name='login'),
    path('register/',views.register_view,name='register'),
    path('logout/',views.Cerrarsesion,name='logout'),
    #categorias
    path('categorias/',views.lista_categorias,name='categorias'),
    path('categorias/nuevo/',views.crear_categoria,name='crear_categoria'),
    path('categorias/<int:categoria_id>/editar',views.editar_categoria,name='editar_categoria'),
    path('categorias/<int:categoria_id>/eliminar',views.eliminar_categoria,name='eliminar_categoria'),   
    #proveedores
    path('proveedores/',views.lista_proveedores,name='proveedores'),
    path('proveedores/nuevo/',views.crear_proveedor,name='crear_proveedor'),
    path('proveedores/<int:proveedor_id>/editar',views.editar_proveedor,name='editar_proveedor'),
    path('proveedores/<int:proveedor_id>/eliminar',views.eliminar_proveedor,name='eliminar_proveedor'),
]

