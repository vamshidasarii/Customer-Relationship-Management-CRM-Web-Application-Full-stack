from django.shortcuts import render, redirect, get_object_or_404
from .models import Teacher

# Show all teachers
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, "index.html", {"allteachers": teachers})

# Add new teacher
def add_teacher(request):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')  # File upload

        teacher = Teacher(
            name=name,
            subject=subject,
            contact=contact,
            email=email,
            image=image
        )
        teacher.save()
        return redirect('all-teachers')
    
    return render(request, 'index.html')

# Update existing teacher
def update_teacher(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.name = request.POST.get('name')
        teacher.subject = request.POST.get('subject')
        teacher.contact = request.POST.get('contact')
        teacher.email = request.POST.get('email')

        if request.FILES.get('image'):
            teacher.image = request.FILES.get('image')  # Only update if new image given

        teacher.save()
        return redirect("all-teachers")

    return render(request, 'index.html', {'teacher': teacher})
def delete_teacher(request, id):
    teacher = Teacher.objects.filter(id = id)
    teacher.delete()

    return redirect("all-teachers")