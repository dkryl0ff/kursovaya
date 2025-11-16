# application/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from .models import Statement
from .forms import StatementForm, StatementEditForm

def student_form(request):
    """Страница для студентов - только форма"""
    if request.method == "POST":
        form = StatementForm(request.POST)
        if form.is_valid():
            statement = form.save()
            messages.success(request, "✅ Заявление успешно отправлено!")
            return redirect('student_form')
        else:
            messages.error(request, "❌ Пожалуйста, исправьте ошибки в форме.")
    else:
        form = StatementForm()

    return render(request, 'student_form.html', {
        'form': form
    })

def teacher_dashboard(request):
    """Страница для преподавателей - таблица с заявлениями"""
    statements = Statement.objects.all().order_by('-created_at')
    
    # Статистика
    total_count = statements.count()
    approved_count = statements.filter(approved='yes').count()
    statement_count = statements.filter(statement='yes').count()
    
    return render(request, 'teacher_dashboard.html', {
        'statements': statements,
        'total_count': total_count,
        'approved_count': approved_count,
        'statement_count': statement_count
    })

def export_to_excel(request):
    """Экспорт данных в Excel"""
    return Statement.get_excel_response()

def delete_statement(request, statement_id):
    """Удаление заявления"""
    if request.method == "POST":
        statement = get_object_or_404(Statement, id=statement_id)
        statement.delete()
        messages.success(request, "✅ Заявление успешно удалено!")
        return redirect('teacher_dashboard')
    
    return redirect('teacher_dashboard')

def edit_statement(request, statement_id):
    """Редактирование заявления"""
    statement = get_object_or_404(Statement, id=statement_id)
    
    if request.method == "POST":
        form = StatementEditForm(request.POST, instance=statement)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Заявление успешно обновлено!")
            return redirect('teacher_dashboard')
        else:
            messages.error(request, "❌ Ошибка при обновлении заявления.")
    
    return redirect('teacher_dashboard')

def quick_edit_statement(request, statement_id):
    """Быстрое редактирование через AJAX"""
    if request.method == "POST" and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        statement = get_object_or_404(Statement, id=statement_id)
        field = request.POST.get('field')
        value = request.POST.get('value')
        
        if field in ['direction', 'head', 'topic', 'work_type', 'approved', 'statement', 'group', 'form_of_education']:
            setattr(statement, field, value)
            statement.save()
            return JsonResponse({'status': 'success', 'message': 'Данные обновлены'})
        
        return JsonResponse({'status': 'error', 'message': 'Неверное поле'})
    
    return JsonResponse({'status': 'error', 'message': 'Неверный запрос'})