def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    choices = request.POST.getlist('choice')
    # Logic count score
    return redirect('onlinecourse:show_exam_result', course_id=course.id)

def show_exam_result(request, course_id):
    context = {}
    # Logic nampilin 'Congratulations'
    return render(request, 'onlinecourse/exam_result.html', context)