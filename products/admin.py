from django.contrib import admin
from .models import Store, Product, PriceEntry

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','category')
    search_fields = ('name','category')

@admin.register(PriceEntry)
class PriceEntryAdmin(admin.ModelAdmin):
    list_display = ('product','store','price','updated_at')
    list_filter = ('store',)
    search_fields = ('product__name',)
