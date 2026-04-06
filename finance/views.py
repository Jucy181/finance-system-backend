from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Transaction
from .serializers import TransactionSerializer
from .services import FinanceService


# Create your views here.
class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    def get_queryset(self):
        queryset = Transaction.objects.all()

        type = self.request.query_params.get('type')
        category = self.request.query_params.get('category')

        if type:
            queryset = queryset.filter(type=type)

        if category:
            queryset = queryset.filter(category=category)

        return queryset


@api_view(['GET'])
def summary_view(request):
    user_id = request.query_params.get('user_id')
    summary = FinanceService.get_summary(user_id)
    return Response(summary)
