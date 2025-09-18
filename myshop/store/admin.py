from django.contrib import admin
from .models import *
from django.http import HttpResponse
import csv
from django.db.models import Count
from django.template.response import TemplateResponse
from django.urls import path

class ProductAdmin(admin.ModelAdmin):
    list_display=("title","price","is_available","created","total_sold")
    list_filter=("price",)

    def total_sold (self,obj):
        return OrderItem.objects.filter(product=obj).aggregate(total=Count('id'))['total']
    total_sold.short_description="تعداد فروش"

class Orderitemiline(admin.TabularInline):
    model=OrderItem
    extra=0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=("full_name","phone","address","total_items")
    inlines=[Orderitemiline]
    actions=['export_order']

    def total_items (self,obj):
        return obj.items.count()
    
    total_items.short_description="آیتم"

    def export_order(self,request,queryset):
        response=HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'
        response.write(u'\ufeff'.encode('utf8'))
        writer=csv.writer(response)
        writer.writerow(['ID','full_name','phone','address','created'])
        for order in queryset.select_related():
            items=';' .join([f"{i.product.title} x {i.quantity}"for i in order.items.all()])
            writer.writerow([
               order.id,order.full_name,order.phone,order.address,order.created.strftime('%Y/%m/%d %H:%M') ,items
            ])
        return response




admin.site.register(Product,ProductAdmin)
admin.site.register(Category)


# admin.site.register(Order,OrderAdmin)
