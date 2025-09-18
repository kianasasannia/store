from django.db import models

class Category (models.Model):
    name =models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Product(models.Model):
    title =models.CharField(max_length=100,blank=False)
    description=models.TextField()
    price=models.DecimalField(max_digits=15,decimal_places=2)
    is_available=models.BooleanField(default=True)
    created=models.DateTimeField(auto_now=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"
    def __str__(self):
        return self.title

class Order(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.full_name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.product.title} - {self.quantity}"
