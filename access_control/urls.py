from django.urls import path
from .views import ProductsView, AssignRoleView

urlpatterns = [
    path("products/", ProductsView.as_view()),  # GET, POST
    path("products/<int:product_id>/", ProductsView.as_view()),  # PUT, DELETE
    path("permissions/assign/", AssignRoleView.as_view()),
]
