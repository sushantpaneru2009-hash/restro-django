from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Category,Book,Student,Borrow_book
from .serializers import CategorySerializer,BookSerializer,StudentSerializer,Borrow_bookSerializer
from datetime import date,timedelta
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import BasePermission
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password



User = get_user_model()


class IsAdminUser(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_staff

class IsStudentUser(BasePermission):
    def has_permission(self, request, view):
        return request.user and not request.user.is_staff



@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard(request):
    return Response({
        "total_books": Book.objects.count(),
        "total_students": Student.objects.count(),
        "total_borrowed_books": Borrow_book.objects.filter(status='borrowed').count(),
        "total_categories": Category.objects.count(),
    })

@api_view(['GET'])
@permission_classes([IsStudentUser])
def student_dashboard(request):
    student = Student.objects.get(user=request.user)
    borrowed_books = Borrow_book.objects.filter(student=student)
    borrowed_list = [
        {
            "book_title": b.book.title,
            "borrow_date": b.borrow_date,
            "returning_date": b.returning_date,
            "status": b.status,
            "fine": b.fine
        } for b in borrowed_books
    ]
    return Response({"student": student.user.username, "borrowed_books": borrowed_list})
    
@api_view(['GET', 'POST']) # List and Create categories
def category_list(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        paginator= PageNumberPagination()
        paginator.page_size=5
        result_page= paginator.paginate_queryset(categories, request)
        serializer = CategorySerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    
    elif request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET', 'PUT', 'DELETE']) # delete and update categories
def category_detail(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response({'error': 'Category not found'}, status=status.HTTP_404_NOT_FOUND)

   
    if request.method == 'GET':
        serializer = CategorySerializer(category)
        return Response(serializer.data)

   
    elif request.method == 'PUT':
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    elif request.method == 'DELETE':
        category.delete()
        return Response({'message': 'Category deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'POST']) # search categories by name
def category_lst(request):
    
    name_query = request.query_params.get('name','').strip()

    if request.method == 'GET':
        if name_query:
            
            categories = Category.objects.filter(name__icontains=name_query)
        else:
            
            categories = Category.objects.all()

        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
#book views
@api_view(['GET', 'POST'])  # List and Create books
def book_list(request):
    if request.method == 'GET':
        books = Book.objects.all()
        paginator= PageNumberPagination()
        paginator.page_size=5
        result_page= paginator.paginate_queryset(books, request)
        serializer = BookSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    
    

    elif request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    


@api_view(['GET', 'PUT', 'DELETE'])   # delete and update books
def book_detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        book.delete()
        return Response({'message': 'Book deleted successfully'}, status=status.HTTP_204_NO_CONTENT)    

@api_view(['GET'])  #search book by title and author

def search_books(request):
    title_query = request.query_params.get('title','' ).strip()
    author_query = request.query_params.get('author','').strip()
    category_query = request.query_params.get('category','').strip()
    if request.method == 'GET':
        books = Book.objects.all()
        if title_query:
            books = books.filter(title__icontains=title_query)
        if author_query:
            books = books.filter(author__icontains=author_query)
        if category_query:
            books = books.filter(category__name__icontains=category_query)
        
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# student views
@api_view(['GET', 'POST'])  # List and Create students
def student_list(request):
    if request.method == 'GET': # get all students
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    # POST new student
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def student_detail(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)

    # GET single student
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    # UPDATE student
    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE student
    if request.method == 'DELETE':
        student.delete()
        return Response({'message': 'Student deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
def register_student(request):
    data = request.data
    username = data.get('username')
    password = data.get('password')
    address = data.get('address')
    phone_number = data.get('phone_number')
    e_mail = data.get('email')


    if not username or not password:
        return Response({'error': 'Username and password required'}, status=400)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already taken'}, status=400)

    # 2) Create User
    user = User.objects.create(
        username=username,
        password=make_password(password),   # securely hashed
        is_staff=False                     # ensure student user
    )

    # 3) Create Student profile
    student = Student.objects.create(
        user=user,
        address=address,
        phone_number=phone_number,
        e_mail=e_mail
    )

    return Response({
        "message": "Student registered successfully",
        "student_id": student.id,
        "username": user.username
    }, status=201)





# search student by name and phone number
@api_view(['GET'])
def search_student(request):
    name_query= request.GET.get('name','').strip()
    phone_query = request.GET.get('phone','').strip()
    
    if request.method == 'GET':
        student = Student.objects.all()
        if name_query:
            student = student.filter(user__username__icontains=name_query)
        if phone_query:
            student = student.filter(phone_number__icontains=phone_query)
        
        serializer = StudentSerializer(student, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
            serializer = StudentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
@api_view(['GET'])
def borrow_book_total_count(request):
    total= Borrow_book.objects.count()
    return Response({'total_borrowed_books': total})  

@api_view(['GET'])
def borrow_book_count_by_id(request, book_id):
    book_title= Book.objects.get(id=book_id).title
    total= Borrow_book.objects.filter(book__id=book_id).count()
    return Response({'total_borrowed_books': total, 'book_title': book_title})

  
   #Borrow book views 
@api_view(['GET', 'POST'])  # List and Create books
def borrow_book_list(request):
    if request.method == 'GET':
        borrows = Borrow_book.objects.all()
        paginator= PageNumberPagination()
        paginator.page_size=5
        result_page= paginator.paginate_queryset(borrows,request)
        serializer = Borrow_bookSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    
    elif request.method == 'POST':
        serializer = Borrow_bookSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(
                borrow_date=date.today(),
                returning_date=date.today() + timedelta(days=15)
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




