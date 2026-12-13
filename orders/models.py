from django.conf import settings
from django.db import models
from store.models import Product
class Order(models.Model):
 STATUS=[("pending","Menunggu Pembayaran"),("process","Diproses"),("done","Selesai"),("cancel","Dibatalkan")]
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="orders")
 name=models.CharField(max_length=120)
 email=models.EmailField()
 address=models.TextField()
 total=models.PositiveIntegerField(default=0)
 status=models.CharField(max_length=12,choices=STATUS,default="pending")
 created=models.DateTimeField(auto_now_add=True)
 def __str__(self): return f"Pesanan #{self.pk}"
class OrderItem(models.Model):
 order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items")
 product=models.ForeignKey(Product,on_delete=models.PROTECT)
 product_name=models.CharField(max_length=150)
 price=models.PositiveIntegerField()
 qty=models.PositiveIntegerField()
 def subtotal(self): return self.price*self.qty
