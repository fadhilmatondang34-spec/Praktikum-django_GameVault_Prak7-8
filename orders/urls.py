from django.urls import path
from . import views
app_name="orders"
urlpatterns=[
 path("checkout/",views.checkout,name="checkout"),
 path("",views.listing,name="list"),
 path("<int:pk>/",views.detail,name="detail"),
]
