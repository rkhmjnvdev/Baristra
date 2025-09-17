from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.http import HttpResponse
import requests

from .models import FAQ, BlogPost, TeamMember
from .forms import ContactForm

def home(request):
    faqs = FAQ.objects.all()
    blogs = BlogPost.objects.all().order_by("-created_at")
    form = ContactForm()
    team = TeamMember.objects.all()
    return render(request, "base.html", {"faqs": faqs, "blogs": blogs,"team": team, "form": form,})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()

            bot_token = "7409547669:AAHAqTl9893hgZq1gAvYCceLrZqnx82uif0"
            chat_id = "-4880098518"
            text = f"""
📩 Новое сообщение:
👤 Имя: {contact.name}
📱 Телефон: {contact.phone}
✉️ Email: {contact.email}
💬 Сообщение: {contact.message}
"""
            url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
            requests.post(url, data={"chat_id": chat_id, "text": text})

            return redirect("home")
    return redirect("home")


def blog_detail(request, slug):
    blog = get_object_or_404(BlogPost, slug=slug)
    return render(request, "base.html", {"blog": blog})
