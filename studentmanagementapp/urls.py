from . import views
from django.urls import path

urlpatterns = [
    path('',views.home_page,name='home_page'),
    path('form',views.student_form,name='student_form'),
    path('stud_view',views.student_view,name='student_view'),
    path('student_update/<int:id>',views.student_update,name='student_update'),
    path('student_delete/<int:id>',views.student_delete,name='student_delete'),
    path('student_detail/<int:id>',views.student_detail,name='student_detail'),
]