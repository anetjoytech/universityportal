from django.contrib import admin
from .models import Department,course,student

#Basic Registration
admin.site.register(Department)

# Advanced Registration (Customizing the grid)
#We create a class to define HOW the data looks in the list 
@admin.register(course)
class courseAdmin(admin.ModelAdmin):
    list_display = ('code','name','department','credits','semester') # columns to show
    list_filter = ('department','semester') # Siderbar filers
    search_fields =('name','code') # Search bar at top 

@admin.register(student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','enrollment_date')
    search_fields = ('first_name','email')
