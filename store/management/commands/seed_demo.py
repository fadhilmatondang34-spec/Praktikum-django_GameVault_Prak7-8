from django.core.management.base import BaseCommand
from store.models import Category,Product
class Command(BaseCommand):
 help="Tambahkan contoh kategori dan produk."
 def handle(self,*args,**kwargs):
  data={
   "Mobile Legends":[("Diamond ML 86","Paket diamond Mobile Legends.",20000,40),("Diamond ML 172","Paket diamond Mobile Legends.",39000,25)],
   "Valorant":[("Valorant Points 475","Paket VP Valorant.",55000,30),("Valorant Points 1000","Paket VP Valorant.",110000,20)],
   "CS2":[("CS2 Starter Item","Contoh produk item CS2.",25000,10)]
  }
  for cat,products in data.items():
   c,_=Category.objects.get_or_create(name=cat)
   for name,desc,price,stock in products:
    Product.objects.get_or_create(name=name,defaults={"category":c,"description":desc,"price":price,"stock":stock})
  self.stdout.write(self.style.SUCCESS("Data demo berhasil ditambahkan."))
