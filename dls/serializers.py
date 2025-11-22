from datetime import datetime
from rest_framework import serializers
from .models import Category,Book,Student,Borrow_book

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name','description']
    def get_ctegory(self, obj):
        return obj.name

class BookSerializer(serializers.ModelSerializer):
    category_name = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    
    class Meta:
        model = Book
        fields = ['id','title','author','category_name','publication_date','isbn','description']
    
    def get_category_name(self, obj):
        return obj.category.name
    def get_description(self, obj):
        return obj.category.description
    
 
    
        
class StudentSerializer(serializers.ModelSerializer):
    username = serializers.SerializerMethodField()
    class Meta:
        model = Student
        fields = ['id','username','address','phone_number','e_mail']
    def get_username(self, obj):
        return obj.user.username

class Borrow_bookSerializer(serializers.ModelSerializer):
    student_username = serializers.SerializerMethodField()
    book_title = serializers.SerializerMethodField()
    fine = serializers.ReadOnlyField()  
    
    class Meta:
        model = Borrow_book
        fields = ['id','student','book','student_username','book_title','borrow_date','returning_date','status','returned_date','fine']
    
    read_only_fields = ['status', 'borrow_date', 'returning_date', 'fine']
    
    def get_student_username(self, obj):
        return obj.student.user.username
    
    def get_book_title(self, obj):
        return obj.book.title
    
