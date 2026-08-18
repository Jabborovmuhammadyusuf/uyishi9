from django.shortcuts import render, redirect
from django.http import HttpRequest

from .models import Category, Phone, Comment
from .forms import CommentForm


def index(request):
    phone = Phone.objects.all()
    categories = Category.objects.all()
    context = {
        'phones': phone,
        'categories': categories
    }
    return render(request, 'main/index.html', context)


def phones_by_category(request, category_id):
    categories = Category.objects.all()
    phones = Phone.objects.filter(category_id=category_id)
    context = {
        "phones": phones,
        "categories": categories
    }
    return render(request, "main/index.html", context)


def detail(request: HttpRequest, phone_id):
    phone = Phone.objects.get(id=phone_id)
    comments = Comment.objects.filter(phone_id=phone_id).order_by('-created')
    context = {"phone": phone, "comments": comments}
    return render(request, "main/detail.html", context)


def save_comment(request: HttpRequest, phone_id):
    if request.user.is_authenticated:
        if request.method == 'POST':
            # text = request.POST.get('text')
            form=CommentForm(data=request.POST)
            if form.is_valid():

                phone = Phone.objects.get(id=phone_id)
                comment = Comment.objects.create(text=form.cleaned_data.get('text'), phone=phone, user=request.user)
            return redirect('detail', phone_id=phone_id)
        else:
            return redirect('home')
    else:
        print('login qiling')
        return redirect('home')


def uppdate_comment(request,comment_id):
    comment=Comment.objects.get(id=comment_id)
    if request.user.is_authenticated and request.user == comment.user:
        if request.method == 'POST':
            form=CommentForm(data=request.POST)
            if form.is_valid():
                comment.text=form.cleaned_data.get("text")
                comment.save()
                return redirect("detail",phone_id=comment.phone.id)
        else:
            form= CommentForm()
        context={
            "form": form
        }
        return render(request, 'main/comment_update.html',context)
    else:
        print("Login qiling")


def delete_comment(request, comment_id):
    comment = Comment.objects.get(id=comment_id)
    if request.user.is_authenticated and (request.user == comment.user or request.user.is_superuser):
        phone_id = comment.phone.id
        comment.delete()
        return redirect("detail", phone_id=phone_id)
    else:
        print("Login qiling")
        return redirect('home')


