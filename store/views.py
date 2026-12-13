from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .models import Product,Category
from .forms import RegisterForm
from .cart import Cart

def home(request):
 return render(request,"store/home.html",{"products":Product.objects.filter(active=True)[:8]})
def product_list(request):
 qs=Product.objects.filter(active=True).select_related("category")
 cats=Category.objects.all()
 q=request.GET.get("q","").strip(); cat=request.GET.get("kategori","")
 if q: qs=qs.filter(name__icontains=q)
 if cat: qs=qs.filter(category__slug=cat)
 return render(request,"store/products.html",{"products":qs,"categories":cats,"q":q,"selected":cat})
def detail(request,slug):
 p=get_object_or_404(Product,slug=slug,active=True)
 return render(request,"store/detail.html",{"product":p})
def register(request):
 if request.user.is_authenticated: return redirect("store:home")
 form=RegisterForm(request.POST or None)
 if request.method=="POST" and form.is_valid():
  user=form.save(); login(request,user); messages.success(request,"Akun berhasil dibuat.")
  return redirect("store:home")
 return render(request,"registration/register.html",{"form":form})
def cart_detail(request): return render(request,"store/cart.html",{"cart":Cart(request)})
@require_POST
def cart_add(request,product_id):
 p=get_object_or_404(Product,id=product_id,active=True)
 try: qty=max(1,int(request.POST.get("qty",1)))
 except ValueError: qty=1
 if p.stock<1: messages.error(request,"Stok habis.")
 else: Cart(request).add(p,qty); messages.success(request,"Produk ditambahkan ke keranjang.")
 return redirect("store:cart")
@require_POST
def cart_remove(request,product_id):
 p=get_object_or_404(Product,id=product_id); Cart(request).remove(p)
 return redirect("store:cart")
