from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, Skill, ContactMessage
from .forms import ProjectForm

def project_list(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/project_list.html', {'projects': projects})

def skill_list(request):
    skills = Skill.objects.all()
    return render(request, 'portfolio/skill_list.html', {'skills': skills})

def project_add(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("project_list")
    else:
        form = ProjectForm()
    return render(request, "portfolio/project_form.html", {"form": form})

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'portfolio/project_detail.html', {'project': project})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, message=message)
        return render(request, 'portfolio/contact_success.html')
    return render(request, 'portfolio/contact.html')
