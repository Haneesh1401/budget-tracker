from django.db import models
import uuid
from django.conf import settings


class Expense(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='expenses'
    )

    amount = models.FloatField()
    category = models.CharField(max_length=100)
    notes = models.TextField(blank=True)

    # 🔥 Emotional tracking
    mood_tag = models.CharField(max_length=50, blank=True)
    guilt_score = models.IntegerField(default=0)

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.amount}"