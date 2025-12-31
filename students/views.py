# students/views.py

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Student


def student_list(request):
    """
    Main page: Displays the list of students with Add/Edit/Delete buttons.
    """
    students = Student.objects.all().order_by('id')
    return render(request, 'students/student_list.html', {'students': students})


@csrf_exempt
@require_http_methods(["POST"])
def student_add_ajax(request):
    """
    AJAX endpoint: Create a new student via modal form.
    """
    try:
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')
        phone = request.POST.get('phone')
        address = request.POST.get('address', '')

        if not all([name, age, course, phone]):
            return JsonResponse({'success': False, 'error': 'All required fields must be filled.'})

        student = Student.objects.create(
            name=name.strip(),
            age=int(age),
            course=course.strip(),
            phone=phone.strip(),
            address=address.strip()
        )

        return JsonResponse({
            'success': True,
            'id': student.pk,
            'name': student.name,
            'age': student.age,
            'course': student.course,
            'phone': student.phone,
            'address': student.address
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


@csrf_exempt
@require_http_methods(["POST"])
def student_edit_ajax(request, pk):
    """
    AJAX endpoint: Update an existing student.
    """
    student = get_object_or_404(Student, pk=pk)

    try:
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')
        phone = request.POST.get('phone')
        address = request.POST.get('address', '')

        if not all([name, age, course, phone]):
            return JsonResponse({'success': False, 'error': 'All required fields must be filled.'})

        student.name = name.strip()
        student.age = int(age)
        student.course = course.strip()
        student.phone = phone.strip()
        student.address = address.strip()
        student.save()

        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})


def get_student(request, pk):
    """
    GET endpoint: Fetch student data for editing in modal.
    """
    student = get_object_or_404(Student, pk=pk)
    data = {
        'id': student.pk,
        'name': student.name,
        'age': student.age,
        'course': student.course,
        'phone': student.phone,
        'address': student.address,
    }
    return JsonResponse(data)


@csrf_exempt
@require_http_methods(["POST"])
def student_delete_ajax(request, pk):
    """
    AJAX endpoint: Delete a student.
    """
    student = get_object_or_404(Student, pk=pk)
    try:
        student.delete()
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})