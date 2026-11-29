from django.db import models


class User(models.Model):

    user_id = models.AutoField(primary_key=True)

    creche_id = models.IntegerField(
        null=True,
        blank=True
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    email = models.EmailField(max_length=150, unique=True)

    password_hash = models.CharField(max_length=255)

    role = models.CharField(max_length=20)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users'
        managed = False

    def __str__(self):
        return self.email
