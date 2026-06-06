from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Watch, Like


# 🏠 HOME + SEARCH
def home(request):
    query = request.GET.get('q')

    if query:
        watches = Watch.objects.filter(name__icontains=query) | Watch.objects.filter(brand__icontains=query)
    else:
        watches = Watch.objects.all()

    return render(request, 'home.html', {
        'watches': watches,
        'query': query
    })


from .models import Watch, Like, Comment

def watch_detail(request, id):
    watch = get_object_or_404(Watch, id=id)

    comments = Comment.objects.filter(watch=watch).order_by('-id')

    if request.method == 'POST':
        name = request.POST.get('name')
        text = request.POST.get('text')

        Comment.objects.create(
            watch=watch,
            name=name,
            text=text
        )

        return redirect('detail', id=watch.id)

    likes_count = Like.objects.filter(watch=watch).count()

    user_liked = False

    if request.user.is_authenticated:
        user_liked = Like.objects.filter(
            user=request.user,
            watch=watch
        ).exists()

    return render(request, 'detail.html', {
        'watch': watch,
        'likes_count': likes_count,
        'user_liked': user_liked,
        'comments': comments
    })

# ❤️ LIKE SYSTEM
@login_required
def like_watch(request, id):
    watch = get_object_or_404(Watch, id=id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        watch=watch
    )

    # unlike
    if not created:
        like.delete()

    return redirect('detail', id=watch.id)


# 🛒 ADD TO CART
def add_to_cart(request, id):
    cart = request.session.get('cart', [])

    if id not in cart:
        cart.append(id)

    request.session['cart'] = cart

    return redirect('cart')


# 🛒 CART PAGE
def cart(request):
    cart = request.session.get('cart', [])

    watches = Watch.objects.filter(id__in=cart)

    total = sum(w.price for w in watches)

    return render(request, 'cart.html', {
        'watches': watches,
        'total': total
    })


# ❌ REMOVE FROM CART
def remove_from_cart(request, id):
    cart = request.session.get('cart', [])

    if id in cart:
        cart.remove(id)

    request.session['cart'] = cart

    return redirect('cart')


# 💳 CHECKOUT
def checkout(request, id):
    watch = get_object_or_404(Watch, id=id)

    return render(request, 'checkout.html', {
        'watch': watch
    })