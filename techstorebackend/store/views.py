from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Cart, Order
from .forms import RegisterForm


def home(request):
    products = Product.objects.all()
    return render(request, "index.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, "product_detail.html", {"product": product})


def add_to_cart(request, pk):
    product = get_object_or_404(Product, id=pk)
    Cart.objects.create(product=product)
    return redirect("/")


def cart(request):
    carts = Cart.objects.all()
    total = sum(item.product.price * item.quantity for item in carts)

    return render(request, "cart.html", {
        "carts": carts,
        "total": total
    })


def remove_from_cart(request, pk):
    cart = get_object_or_404(Cart, id=pk)
    cart.delete()
    return redirect("cart")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            return redirect("/login/")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


def place_order(request):
    if request.method == "POST":
        customer = request.POST.get("customer")
        address = request.POST.get("address")
        phone = request.POST.get("phone")
        payment = request.POST.get("payment")

        # Demo purpose only
        upi_id = request.POST.get("upi_id", "")

        carts = Cart.objects.all()

        for item in carts:
            Order.objects.create(
                product=item.product,
                quantity=item.quantity,
                customer=customer,
                address=address,
                phone=phone,
                payment=payment
            )

        carts.delete()

        return render(request, "order_success.html", {
            "payment": payment,
            "upi_id": upi_id,
        })

    return render(request, "order.html")