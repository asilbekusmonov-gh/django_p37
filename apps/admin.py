import csv

from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.db.models import Count
from django.http import HttpResponse

from apps.models import University, Student


class StudentAdmin(admin.StackedInline):
    list_display = ('first_name', 'last_name', 'university')
    model = Student
    extra = 1

    # search_fields = ('first_name', 'category__name')

    # actions = ['export_students_csv']
    #
    # def export_students_csv(self, request, queryset):
    #     response = HttpResponse(content_type='text/csv')
    #     response['Content-Disposition'] = f'attachment; filename="students.csv"'
    #     writer = csv.writer(response)
    #
    #     writer.writerow(['ID', 'First Name', 'Full Name'])
    #
    #     for student in queryset:
    #         writer.writerow([student.id, student.first_name, student.full_name])
    #
    #     return response
    # export_students_csv.short_description = 'Export Students'

    # def has_add_permission(self, request):
    #     if self.model.objects.count() >= 3: # -----> restrict add
    #         return False
    #     return super().has_add_permission(request)



    # def get_actions(self, request):
    #     actions = super().get_actions(request)
    #     if 'delete_selected' in actions:        #  ---> remove delete selected
    #         del actions['delete_selected']
    #
    #     return actions


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ('name', 'student_count', 'has_student')
    inlines = [StudentAdmin]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        qs = qs.annotate(_student_count=Count('student'))
        return qs

    def student_count(self, obj):
        return obj._student_count

    def has_student(self, obj):
        return obj._student_count > 0


    has_student.boolean = True

    student_count.admin_order_field = '_student__count'

    # date_hierarchy = 'added_on'
    # readonly_fields = ('student_count', 'has_student')

    # def get_queryset(self, request):
    #     qs = super().get_queryset(request)
    #     qs = qs.annotate(_student_count=Count('student'))
    #     return qs
    #
    # def has_student(self, obj):
    #     return obj._student_count > 0
    #
    # def student_count(self, obj):
    #     return obj._student_count
    #
    # has_student.boolean = True
    # has_student.short_description = 'Student'
    # student_count.admin_order_field = '_student__count'


admin.site.unregister(Group)
admin.site.unregister(User)
