from django.urls import path
from . import views
app_name="store"
urlpatterns=[
 path("",views.home,name="home"),
 path("produk/",views.product_list,name="products"),
 path("produk/<slug:slug>/",views.detail,name="detail"),
 path("keranjang/",views.cart_detail,name="cart"),
 path("keranjang/tambah/<int:product_id>/",views.cart_add,name="cart_add"),
 path("keranjang/hapus/<int:product_id>/",views.cart_remove,name="cart_remove"),
]
