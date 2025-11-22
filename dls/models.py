

from django.contrib.auth.models import AbstractUser
from django.db import models
from datetime import date, timedelta


class User(AbstractUser):
    pass

class Category(models.Model):
    name = models.CharField(max_length=30)
    description= models.TextField()
    
    def __str__(self):
        return self.name 
    
 
class Book(models.Model):
    title = models.CharField()
    author = models.CharField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    publication_date = models.DateField()
    isbn = models.CharField(max_length=13, unique=True)
    
    def __str__(self):
        return self.title



class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=10)
    e_mail = models.EmailField()
    
    def __str__(self):
        return self.user.username

def return_due_date():
    return date.today() + timedelta(days=15)


class Borrow_book (models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateField(default=date.today)
    returning_date = models.DateField(default = return_due_date)
    STATUS_CHOICE =[
        ('borrowed', 'B'),
        ('returned', 'R'),
        ('overdue', 'O'),
    ]
    status= models.CharField(max_length=10, choices=STATUS_CHOICE, default='borrowed', editable=False)
    returned_date = models.DateField(null=True, blank=True)
    fine= models.IntegerField(default=0)
    
    @property
    def fine(self):
        if self.status == 'overdue' and self.returned_date:
            days_overdue = (self.returned_date - self.returning_date).days
            return max(days_overdue * 10, 0)
        return 0
    
    def save(self, *args, **kwargs):
        if self.returned_date:
            if self.returned_date > self.returning_date:
                self.status = 'overdue'
            elif self.status != 'overdue':
                self.status = 'returned'  
        super().save(*args, **kwargs)
    
    
    
    def __str__(self):
        return f"{self.student.user.username} borrowed {self.book.title} and due on {self.returning_date}"


# class Fine(models.Model):
#     borrow_record = models.OneToOneField(Borrow_book,on_delete=models.CASCADE)
#     fine_amount = models.IntegerField(default=0)
    
#     def calculate_fine(self):
#         if self.borrow_record.status == 'overdue':
#             days_overdue = (date.today() - self.Borrow_record.returning_date).days
#             self.fine_amount = days_overdue * 20  
#         else:
#             self.fine_amount = 0
#         self.save()
        
#     def __str__(self):
#         return f"Fine for {self.borrow_record.student.user.username} so please pay it on time"
    

