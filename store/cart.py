from .models import Product
class Cart:
 def __init__(self,request):
  self.session=request.session
  self.data=self.session.get("cart",{})
 def save(self):
  self.session["cart"]=self.data
  self.session.modified=True
 def add(self,product,qty=1):
  key=str(product.id)
  old=self.data.get(key,{"qty":0})
  old["qty"]=min(product.stock,old["qty"]+qty)
  if old["qty"]>0: self.data[key]=old
  self.save()
 def remove(self,product):
  self.data.pop(str(product.id),None); self.save()
 def clear(self):
  self.data={}; self.save()
 def __iter__(self):
  products=Product.objects.filter(id__in=self.data.keys(),active=True)
  for p in products:
   qty=self.data[str(p.id)]["qty"]
   yield {"product":p,"qty":qty,"subtotal":p.price*qty}
 def total(self): return sum(x["subtotal"] for x in self)
 def __bool__(self): return bool(self.data)
