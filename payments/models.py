from django.db import models
from django.contrib.auth.models import User
from cart.models import Item,Cart

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order_id = models.CharField(max_length=200)
    payment_id = models.CharField(max_length=200, blank=True)
    signature = models.CharField(max_length=200, blank=True)
    amount = models.IntegerField()
    status = models.BooleanField(default=False)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE,null=True,blank=True)

    def save(self, *args, **kwargs):
        self.amount = self.cart.total_amount()
        super().save(*args, **kwargs)