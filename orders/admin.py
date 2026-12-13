from django.contrib import admin
from .models import Order,OrderItem
class ItemInline(admin.TabularInline):
 model=OrderItem
 extra=0
 readonly_fields=("product","product_name","price","qty")
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
 list_display=("id","user","name","total","status","created")
 list_editable=("status",)
 list_filter=("status",)
 inlines=[ItemInline]
