from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import ContactMessage, GalleryImage, Program, TeamMember


def home(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        text = request.POST.get("message", "").strip()
        if name and email and text:
            ContactMessage.objects.create(name=name, email=email, message=text)
            messages.success(request, "Message sent. We will get back to you soon.")
        else:
            messages.error(request, "Please fill in your name, email and message.")
        return redirect("/#contact")
    return render(request, "core/home.html", {
        "programs": Program.objects.filter(is_active=True),
        "gallery": GalleryImage.objects.filter(is_active=True),
        "team": TeamMember.objects.filter(is_active=True),
    })


def program_detail(request, slug):
    program = get_object_or_404(Program, slug=slug, is_active=True)
    others = Program.objects.filter(is_active=True).exclude(pk=program.pk)[:3]
    return render(request, "core/program_detail.html", {"program": program, "others": others})
