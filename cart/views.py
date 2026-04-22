import uuid
from urllib import request

from django.shortcuts import render,redirect
from django.utils.decorators import method_decorator
from django.views import View

from cart.models import Cart,Order,OrderItem
from django.views.decorators.csrf import csrf_exempt
from shop.models import Product

from cart.forms import OrderForm

import razorpay

# Create your views here.

class AddToCart(View):
    def get(self,request,i):
        u=request.user
        p=Product.objects.get(id=i)

        try:
            c=Cart.objects.get(user=u,product=p)
            c.quantity=c.quantity+1
            c.save()
        except:
            c=Cart.objects.create(user=u,product=p,quantity=1)
            c.save()
        return redirect('cart:viewcart')


class CartView(View):
    def get(self,request):
        u=request.user
        c=Cart.objects.filter(user=u)
        #total
        total = 0
        for i in c:
            total = total + (i.quantity*i.product.price)
        context={'cart':c,'total':total}
        return render(request,'cart.html',context)


class CartRemove(View):
    def get(self,request,i):
        try:
            c = Cart.objects.get(id=i)
            c.delete()
        except:
            pass
        return redirect('cart:viewcart')


class CartDecrement(View):
    def get(self,request,i):
        try:
            c=Cart.objects.get(id=i)
            if c.quantity>1:
                c.quantity=c.quantity-1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:viewcart')


class Checkout(View):
    def get(self,request):
        form_instance = OrderForm()
        context = {'form':form_instance}
        return render(request,'checkout.html',context)
    def post(self,request):
        form_instance = OrderForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.save(commit=False)
            #user
            user= request.user
            u.user=user
            #total amount
            c = Cart.objects.filter(user=user)
            total = 0
            for i in c:
                total = total + (i.quantity*i.product.price)
            u.amount=total
            u.save()
            if u.payment_method=='ONLINE':
                # create a razorpay client connection using key
                client = razorpay.Client(auth=('rzp_test_SeUjg9LaOYVGTN','OFOCKY13QG1jb51IZv65gdG4'))
                # create a new order in razorpay
                response_payment = client.order.create({'amount':u.amount*100,'currency':'INR'})
                print(response_payment)
                # retrive the order id from response payment
                oid=response_payment['id']
                # add order id in our db table
                u.order_id=oid
                u.save()
                context = {'payment':response_payment}
                return render(request, 'payment.html', context)
            else:#COD
                id=uuid.uuid4().hex[:14]
                i='order_COD'+id
                u.order_id=i
                u.is_ordered = True
                u.save()

                c=Cart.objects.filter(user=user)
                for i in c:
                    items = OrderItem.objects.create(order=u,product=i.product,quantity=i.quantity)
                    items.save()
                c.delete()
            #orderid

            #isordered true
            return render(request,'payment.html')


@method_decorator(csrf_exempt,name='dispatch')
class PaymentSuccess(View):
    def post(self,request):
        response = request.POST
        print(response)
        id = response['razorpay_order_id']
        o=Order.objects.get(order_id=id)
        o.is_ordered = True
        o.save()

        # order items
        c= Cart.objects.filter(user=o.user)
        for i in c:
            items = OrderItem.objects.create(order=o,product=i.product,quantity=i.quantity)
            items.save()
        c.delete()
        return render(request,'paymentsuccess.html')

class OrderSummary(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u,is_ordered=True)
        context = {'order':o}
        return render(request,'ordersummary.html',context)






