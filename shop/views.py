from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages

from shop.forms import SignUpForm,LoginForm
from shop.models import Category

from shop.forms import AddProductForm, AddCategoryForm

from shop.models import Product

from shop.forms import AddStockForm


# Create your views here.
class Categorys(View):
    def get(self, request):
        c = Category.objects.all()
        context = {'category':c}
        return render(request, 'category.html',context)

class Products(View):
    def get(self, request,i):
        c = Category.objects.get(id=i)
        context = {'category': c}
        return render(request, 'product.html',context)



class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html',context)
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u= data['username']
            p= data['password']
            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                return render(request, 'category.html')
            elif user:
                login(request, user)
                return redirect('shop:Category')
            else:
                messages.error(request, 'Username or password is incorrect')
                return render(request, 'login.html')

class Register(View):
    def get(self, request):
        form_instance = SignUpForm()
        context = {'form':form_instance}
        return render(request, 'register.html',context)
    def post(self,request):
        form_instance = SignUpForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:Login')

class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('shop:Login')


class AddProduct(View):
    def get(self, request):
        form_instance = AddProductForm()
        context = {'form':form_instance}
        return render(request, 'addproduct.html',context)
    def post(self,request):
        form_instance = AddProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:AddProduct')


class AddCategory(View):
    def get(self, request):
        form_instance = AddCategoryForm()
        context = {'form':form_instance}
        return render(request, 'addcategory.html',context)
    def post(self,request):
        form_instance = AddCategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:Category')


class ProductDetail(View):
    def get(self, request,i):
        p = Product.objects.get(id=i)
        context = {'product':p}
        return render(request, 'productdetail.html',context)

class AddStock(View):
    def get(self, request,i):
        s = Product.objects.get(id=i)
        form = AddStockForm(instance=s)
        context = {'form':form}
        return render(request, 'addstock.html',context)
    def post(self,request,i):
        s= Product.objects.get(id=i)
        form = AddStockForm(request.POST,instance=s)
        if form.is_valid():
            form.save()
        return redirect('shop:Category')






