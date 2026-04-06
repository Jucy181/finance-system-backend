from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet,summary_view

router = DefaultRouter()
router.register(r'transactions',TransactionViewSet, basename='transactions')

urlpatterns = [
    path('', include(router.urls)),
    path('summary/',summary_view),
]