from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse,JsonResponse
from django.template import loader
from .models import Product,Category,Order,OrderItem
from .forms import Searchform,OrderForm,SignupForm
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
import csv


def product_list(request):
    form =Searchform(request.GET or None)
    categories = Category.objects.all()
    products = Product.objects.all()
    if form.is_valid():
        query=form.cleaned_data.get('q')
        if query:
            products = products.filter(title__icontains=query)
    cart = request.session.get('cart', {})
    cart_count = sum(cart.values())
    return render(request, "product_list.html", {
        "products": products,
        "categories": categories,
        "form":form,
        "cart_count": cart_count,
    })


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})


def product_by_category (request,category_id):
    categories=Category.objects.all()
    selected_category= get_object_or_404(Category,id=category_id)
    products=Product.objects.filter(category=selected_category)
    return render(request,"product_list.html",
                  {"products":products,
                   "categories":categories,
                   "selected_category":selected_category})

def add_to_cart(request,product_id):
    cart=request.session.get('cart',{})
    cart[str(product_id)]=cart.get(str(product_id),0)+1
    request.session['cart']=cart
    return redirect('product_list')

def cart_view(request):
    cart=request.session.get('cart',{})
    products=Product.objects.filter(id__in=cart.keys())
    cart_items = []
    total_price = 0
    for product in products:
        quantity =cart[str(product.id)]
        item_total=product.price * quantity
        total_price +=item_total
        cart_items.append({"product":product,
                       "quantity":quantity ,
                       "item_total":item_total,
                       })
    context={
        "cart_items":cart_items,
        "total_price":total_price,
    }
    return render(request,'cart.html',context)

def remove_from_cart(request,product_id):
    cart=request.session.get('cart',{})
    if str(product_id) in cart :
        del cart[str(product_id)]
        request.session['cart']=cart
        return redirect('cart_view')

def increase_quantity (request,product_id):
    cart=request.session.get('cart',{})
    cart[str(product_id)]=cart.get(str(product_id),0)+1
    request.session['cart']=cart
    return redirect('cart_view')

def decrease_quantity (request,product_id):
    cart=request.session.get('cart',{})
    if str(product_id) in cart :
        if cart[str(product_id)] >1:
            cart[str(product_id)] -=1
        else:
             del cart[str(product_id)]
    request.session['cart']=cart
    return redirect('cart_view')

def checkout_view (request):
    cart = request.session.get('cart', {})
    products=Product.objects.filter(id__in=cart.keys())

    if request.method =="POST":
        form=OrderForm(request.POST)
        if form.is_valid():
            order=form.save()
            for x in products:
                quantity=cart.get(str(x.id),0)
                OrderItem.objects.create(order=order,product=x,quantity=quantity)
            request.session['cart']={}
            return render(request,'order_sucsess.html',{'order':order})
    else:
        form=OrderForm()
    return render(request,'checkout.html',{'form':form,'products':products,"cart":cart})

def signup_view(request):
    if request.method =="POST":
        form=SignupForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            messages.success(request,"ثبت نام شما موفقیت آمیز بود")
            return redirect('product_list')
    else:
        form=SignupForm()
    return render(request,"signup.html",{'form':form})

def order_list (request):
    cart = request.session.get('cart', {})
    products=Product.objects.filter(id__in=cart.keys())
    orders=Order.objects.all().order_by('-created')
    return render (request,"order_list.html",{'orders':orders,"products":products})

def add_to_wishlist (request,product_id):
    wishlist = request.session.get('wishlist', [])
    if product_id  not in wishlist :
        wishlist.append(product_id)
    request.session['wishlist']=wishlist
    return redirect("wishlist_view")

def whishlist_view(request):
    wishlist = request.session.get('wishlist', [])
    products=Product.objects.filter(id__in=wishlist)
    return render(request,'wishlist.html',{'products':products})

@staff_member_required
def export_csv(request):
    response=HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="all-orders.csv"'
    response.write(u'\ufeff'.encode('utf8'))
    writer=csv.writer(response)
    writer.writerow(['ID','full_name','phone','address','created'])
    orders=Order.objects.all().iterator()
    for x in orders:
        writer.writerow([x.id,x.full_name,x.phone,x.address,x.created])
    return response

    

def api_products(request):
    products=list(Product.objects.values('id','title','price'))
    return JsonResponse(products,safe=False,json_dumps_params={'ensure_ascii':False})
 