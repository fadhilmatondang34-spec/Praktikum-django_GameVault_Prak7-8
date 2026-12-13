from django.db import models
from django.utils.text import slugify
class Category(models.Model):
 name=models.CharField(max_length=80,unique=True)
 slug=models.SlugField(unique=True,blank=True)
 def save(self,*args,**kwargs):
  if not self.slug: self.slug=slugify(self.name)
  super().save(*args,**kwargs)
 def __str__(self): return self.name
class Product(models.Model):
 category=models.ForeignKey(Category,on_delete=models.PROTECT,related_name="products")
 name=models.CharField(max_length=150)
 slug=models.SlugField(unique=True,blank=True)
 description=models.TextField()
 price=models.PositiveIntegerField()
 stock=models.PositiveIntegerField(default=0)
 image=models.ImageField(upload_to="products/",blank=True,null=True)
 active=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=["-created_at"]
 def save(self,*args,**kwargs):
  if not self.slug:
   base=slugify(self.name); slug=base; n=1
   while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
    n+=1; slug=f"{base}-{n}"
   self.slug=slug
  super().save(*args,**kwargs)
 def __str__(self): return self.name
