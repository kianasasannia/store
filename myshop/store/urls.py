from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.product_list, name='product_list'),  
    path('product/<int:id>/', views.product_detail, name='product_detail'), 
    path('category/<int:category_id>/', views.product_by_category, name='products_by_category'),
    path('add-to-cart/<int:product_id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/',views.cart_view,name='cart_view'),
    path('remove/<int:product_id>/',views.remove_from_cart,name='remove_from_cart'),
    path('cart/increase/<int:product_id>',views.increase_quantity,name="increase_quantity"),
    path('cart/decrease/<int:product_id>',views.decrease_quantity,name="decrease_quantity"),
    path('checkout/',views.checkout_view , name="checkout"),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/',views.signup_view,name='signup'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('orders/',views.order_list,name="order_list"),
    path('wishlist/',views.whishlist_view,name="wishlist_view"),
    path('wishlist/add/<int:product_id>/',views.add_to_wishlist,name="add_to_wishlist"),
    path('export/orders/csv',views.export_csv,name="'export_csv"),
    path('api/products/',views.api_products,name="api_products"),


    
]
 