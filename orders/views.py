from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.shortcuts import render,redirect,get_object_or_404
from store.cart import Cart
from .forms import CheckoutForm
from .models import Order,OrderItem

@login_required
def checkout(request):
 cart=Cart(request); items=list(cart)
 if not items:
  messages.warning(request,"Keranjang kosong."); return redirect("store:products")
 form=CheckoutForm(request.POST or None,initial={"name":request.user.username,"email":request.user.email})
 if request.method=="POST" and form.is_valid():
  with transaction.atomic():
   order=form.save(commit=False); order.user=request.user; order.total=cart.total(); order.save()
   for item in items:
    p=item["product"]; qty=item["qty"]
    if p.stock<qty:
     order.delete(); messages.error(request,f"Stok {p.name} tidak cukup."); return redirect("store:cart")
    OrderItem.objects.create(order=order,product=p,product_name=p.name,price=p.price,qty=qty)
    p.stock-=qty; p.save(update_fields=["stock"])
   cart.clear()
  return redirect("orders:detail",pk=order.pk)
 return render(request,"orders/checkout.html",{"form":form,"items":items,"total":cart.total()})
@login_required
def listing(request):
 return render(request,"orders/list.html",{"orders":Order.objects.filter(user=request.user)})
@login_required
def detail(request,pk):
 order=get_object_or_404(Order,pk=pk,user=request.user)
 return render(request,"orders/detail.html",{"order":order})
