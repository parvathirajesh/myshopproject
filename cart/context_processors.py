from cart.models import Cart

def cart_items(request):
    u= request.user
    total = 0
    try:
        cart = Cart.objects.filter(user=u)
        for i in cart:
            # print(i.quantity)
            total += i.quantity

    except:
        total = 0
    return {'count':total}
