# application/models.py
from django.db import models
from django.http import HttpResponse
from django.urls import reverse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
import io

class Statement(models.Model):
    WORK_TYPE_CHOICES = [
        ('course', 'Курсовая работа'),
        ('master', 'Магистерская диссертация'),
        ('bachelor', 'Бакалаврская работа'),
        ('other', 'Другое'),
    ]
    
    DIRECTION_CHOICES = [
        ('01.03.02', '01.03.02'),
        ('02.03.02', '02.03.02'),
        ('09.03.03', '09.03.03'),
    ]
    FUNDING_CHOICES = [
        ('б', 'Бюджет'),
        ('д', 'Договорная основа'),
    ]
    YES_NO_CHOICES = [
        ('yes', 'Да'),
        ('no', 'Нет'),
    ]

    work_type = models.CharField(
        max_length=10,
        choices=WORK_TYPE_CHOICES,
        default='course',
        verbose_name="Тип работы"
    )
    direction = models.CharField(
        max_length=10,
        choices=DIRECTION_CHOICES,
        verbose_name="Направление"
    )
    fullname = models.CharField(max_length=100, verbose_name="ФИО")
    form_of_education = models.CharField(
        max_length=1,
        choices=FUNDING_CHOICES,
        verbose_name="Форма обучения"
    )
    head = models.CharField(max_length=100, verbose_name="Научный руководитель")
    topic = models.CharField(max_length=200, verbose_name="Тема работы")
    approved = models.CharField(
        max_length=3,
        choices=YES_NO_CHOICES,
        default='no',
        verbose_name="Согласовано с руководителем"
    )
    statement = models.CharField(
        max_length=3,
        choices=YES_NO_CHOICES,
        default='no',
        verbose_name="Наличие заявления"
    )
    group = models.CharField(max_length=10, verbose_name="Группа")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"{self.fullname} ({self.group}) - {self.get_work_type_display()}"

    class Meta:
        verbose_name = "Заявление"
        verbose_name_plural = "Заявления"
        ordering = ['-created_at']

    def get_absolute_url(self):
        return reverse('teacher_dashboard')

    @classmethod
    def export_to_excel(cls, queryset=None):
        """Экспорт данных в Excel в одной таблице"""
        if queryset is None:
            queryset = cls.objects.all().order_by('id')
        
        wb = Workbook()
        ws = wb.active
        ws.title = "Заявления студентов"
        
        headers = [
            '№', 'Направление', 'ФИО', 'Научный руководитель', 
            'Тема работы', 'Вид работы', 'Согласовано с руководителем', 
            'Наличие заявления', 'Группа'
        ]
        
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_alignment = Alignment(horizontal="center", vertical="center")
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
        
        for row, statement in enumerate(queryset, 2):
            ws.cell(row=row, column=1, value=row-1)
            ws.cell(row=row, column=2, value=statement.get_direction_display())
            ws.cell(row=row, column=3, value=statement.fullname)
            ws.cell(row=row, column=4, value=statement.head)
            ws.cell(row=row, column=5, value=statement.topic)
            ws.cell(row=row, column=6, value=statement.get_work_type_display())
            ws.cell(row=row, column=7, value=statement.get_approved_display())
            ws.cell(row=row, column=8, value=statement.get_statement_display())
            ws.cell(row=row, column=9, value=statement.group)
        
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = (max_length + 2) * 1.2
            ws.column_dimensions[column_letter].width = adjusted_width
        
        buffer = io.BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        
        return buffer

    @classmethod
    def get_excel_response(cls, queryset=None, filename="заявления_студентов.xlsx"):
        buffer = cls.export_to_excel(queryset)
        response = HttpResponse(
            buffer.getvalue(),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response