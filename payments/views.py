from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from django.contrib.auth.decorators import login_required
import razorpay
from django.views.decorators.csrf import csrf_exempt

from cart.models import Cart
from .models import Payment


@login_required
def checkout(request):
    cart = Cart.objects.get(user=request.user)
    total_amount = cart.total_amount()
    amount_in_paise = int(total_amount * 100)

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    try:
        razorpay_order = client.order.create({
            "amount": amount_in_paise,
            "currency": "INR",
            "payment_capture": 1
        })
    except Exception as e:
        print("Razorpay order creation error:", e)
        return HttpResponse("Payment setup failed: " + str(e))

    payment = Payment.objects.create(
        user=request.user,
        cart=cart,
        order_id=razorpay_order['id'],
        amount=amount_in_paise
    )

    context = {
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "order_id": razorpay_order['id'],
        "amount": amount_in_paise,
        "display_amount": total_amount
    }

    return render(request, "checkout.html", context)


from django.shortcuts import redirect

@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        razorpay_order_id = request.POST.get("razorpay_order_id")
        razorpay_payment_id = request.POST.get("razorpay_payment_id")
        razorpay_signature = request.POST.get("razorpay_signature")

        payment = Payment.objects.get(order_id=razorpay_order_id)
        payment.payment_id = razorpay_payment_id
        payment.signature = razorpay_signature
        payment.status = True
        payment.save()

        payment.cart.items.all().delete()

        return redirect("payments:thank_you")

    return redirect("payments:checkout")
