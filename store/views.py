from rest_framework import viewsets, permissions
from .models import Category, Product, Order, Banner
from .serializers import CategorySerializer, ProductSerializer, OrderSerializer, BannerSerializer
class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission: Read-only for anyone, write for admin only.
    """
    def has_permission(self, request, view):
        # Safe methods: GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True
        # Other methods (POST, PUT, DELETE) require admin
        return request.user and request.user.is_staff
    
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]  # Only admins can manage categories

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    search_fields = ['name', 'description']  
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]  # Customers can view their orders

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)
class BannerViewSet(viewsets.ModelViewSet):
    queryset = Banner.objects.all()
    serializer_class = BannerSerializer
    permission_classes = [IsAdminOrReadOnly]  # Public read, admin can edit



