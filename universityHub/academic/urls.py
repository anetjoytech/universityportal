from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

#1. create a router 
router = DefaultRouter()

#2.register viewsets 
#'courses' is the url prefix
router.register(r'courses', views.CourseViewSet)
router.register(r'students', views.StudentViewSet)


urlpatterns = [
    #path('student/',views.student_list),

    #Path(route,view,name)
    path('hello/',views.hello_world, name='hello'),
    path('courses/',views.course_list, name='course_list'),
    path("register-student/", views.student_create, name="student_create"),
    path("register/",views.register_user,name="register"),
    path("delete-student/<int:id>/",views.delete_student,name="delete_student"),
    path("profile/<int:id>/",views.student_profile,name="student_profile"),
    path("logout/", views.logout_user, name="logout"),
    #path("api/courses/", views.api_course_list),
    #---------------DRF ROUTER ------------
    path('api/', include(router.urls)),
]   