from django.http import HttpResponse
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import category_list, category_detail, category_lst,book_list, book_detail
from .views import search_books,student_list,student_detail,search_student,borrow_book_list ,borrow_book_total_count
from .views import borrow_book_count_by_id as borr_cnt, admin_dashboard, student_dashboard, register_student
from django.urls import path


def welcome(request):
    html = """
    <html>
        <body style="background-color: #f2f2f2; text-align: center; font-family: Arial, sans-serif; margin-top: 100px;">
            <h1 style="font-size: 60px; color: #2c3e50;">Welcome to Library Management</h1>
            <p style="font-size: 20px; color: #555;">One of the best choices for your reading journey.</p> 
        </body>
    </html>
    """
    return HttpResponse(html)


def home(request):
    return HttpResponse("Welcome to the Digital Library System")

urlpatterns = [
    path('/', home, name='home'),
    path('', welcome, name='welcome'),  # Welcome page
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/admin/dashboard/', admin_dashboard, name='admin_dashboard'),
    path('register-student/', register_student, name='register_student'),
    path('api/student/dashboard/', student_dashboard, name='student_dashboard'),
    path('categories/', category_list, name='category-list'), # List and Create categories
    path('categories/<int:pk>/', category_detail, name='category-detail'),# delete and update categories
    path('categories/', category_lst, name='category-list-by-name'), #search categories by name
    path('book/',book_list, name='book-list'),# List and Create books
    path('book/', book_list, name='book-list'),# deletebooks
    path('book/<int:pk>/', book_detail, name='book_detail'),
    path('book/search/', search_books, name='search-books-by-title-author-category'),#search book by title and author
    path('student/',student_list,name='student-list '),# List and Create students
    path('student/<int:id>/', student_detail, name='student_detail'),# delete student
    path('student/search/', search_student, name='student-search-by-username-phone_number'),#search student by username and phone_number
    path('borrow_book/',borrow_book_list,name='borrow-book-list '), # List and Create borrow books
    path('borrow_book/count/', borrow_book_total_count, name='borrow-book-total'),
    path('borrow_book/count/<int:book_id>',borr_cnt, name='borrow-book-count-by-id'),
     # total borrowed books
    
    # ('api/v1/', include('')),
    ]


# urlpatterns = []
#    # connect your app urls (optional if you have one)

# ]d



    
