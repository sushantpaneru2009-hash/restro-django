from django.contrib import admin
from .models import Category,Book,Student,Borrow_book
from django.contrib.auth.models import User



# Register your models here.
class categoryAdmin(admin.ModelAdmin):
    list_display = ('name','description')
    search_fields = ('name',)
admin.site.register(Category,categoryAdmin)  

class  bookAdmin(admin.ModelAdmin):
    list_display = ('title','author','category','publication_date','isbn')
    search_fields = ('title','author','isbn')
    list_filter = ('category','publication_date','author')
admin.site.register(Book,bookAdmin)

class studentAdmin(admin.ModelAdmin):
    list_display = ['user','address','phone_number','e_mail']
    search_fields = ['user']
admin.site.register(Student,studentAdmin)

class borrow_bookAdmin(admin.ModelAdmin):
    list_display = ('student','book','borrow_date','returning_date','status','returned_date')
    search_fields = ('student','book')
    list_filter = ('status','borrow_date')
admin.site.register(Borrow_book,borrow_bookAdmin)

# class fineAdmin (admin.ModelAdmin):
#     list_display = ('borrow_record','fine_amount')
#     search_fields = ['fine_amount']
# admin.site.register(Fine,fineAdmin)