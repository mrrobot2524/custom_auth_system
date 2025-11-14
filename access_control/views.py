from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from users.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated
from .models import Permission, UserRole, Role
from users.models import User

# Мок-список продуктов
PRODUCTS = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Phone"},
]

# Вспомогательная функция проверки прав
def has_permission(user, resource, action):
    roles = UserRole.objects.filter(user=user)
    perms = Permission.objects.filter(role__in=[r.role for r in roles], resource=resource)
    for p in perms:
        if action == "read" and p.can_read:
            return True
        if action == "create" and p.can_create:
            return True
        if action == "update" and p.can_update:
            return True
        if action == "delete" and p.can_delete:
            return True
    return False

class ProductsView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not has_permission(request.user, "products", "read"):
            return Response({"detail": "Forbidden"}, status=403)
        return Response(PRODUCTS)

    def post(self, request):
        if not has_permission(request.user, "products", "create"):
            return Response({"detail": "Forbidden"}, status=403)
        data = request.data
        new_product = {"id": len(PRODUCTS) + 1, "name": data.get("name", "Unnamed Product")}
        PRODUCTS.append(new_product)
        return Response(new_product, status=status.HTTP_201_CREATED)

class ProductDetailView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, product_id):
        if not has_permission(request.user, "products", "update"):
            return Response({"detail": "Forbidden"}, status=403)
        for p in PRODUCTS:
            if p["id"] == product_id:
                p["name"] = request.data.get("name", p["name"])
                return Response(p)
        return Response({"detail": "Product not found"}, status=404)

    def delete(self, request, product_id):
        if not has_permission(request.user, "products", "delete"):
            return Response({"detail": "Forbidden"}, status=403)
        for i, p in enumerate(PRODUCTS):
            if p["id"] == product_id:
                PRODUCTS.pop(i)
                return Response({"message": "Product deleted"})
        return Response({"detail": "Product not found"}, status=404)

class AssignRoleView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Проверяем, что текущий пользователь имеет роль "admin"
        user_roles = UserRole.objects.filter(user=request.user)
        is_admin = any(r.role.name.lower() == "admin" for r in user_roles)
        if not is_admin:
            return Response({"detail": "Forbidden"}, status=403)

        user_id = request.data.get("user_id")
        role_id = request.data.get("role_id")

        try:
            target_user = User.objects.get(id=user_id)
            role = Role.objects.get(id=role_id)
        except (User.DoesNotExist, Role.DoesNotExist):
            return Response({"detail": "User or Role not found"}, status=404)

        # Проверяем, что роль ещё не назначена
        if UserRole.objects.filter(user=target_user, role=role).exists():
            return Response({"message": "Role already assigned"}, status=200)

        # Назначаем роль
        UserRole.objects.create(user=target_user, role=role)
        return Response({"message": "Role assigned"}, status=200)
