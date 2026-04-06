from django.db.models import Sum
from .models import Transaction


class FinanceService:
    @staticmethod
    def get_summary(user_id):
        transactions = Transaction.objects.filter(user_id=user_id)
        income = transactions.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = transactions.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

        return {
            "total_income": income,
            "total_expense": expense,
            "balance": income-expense
        }