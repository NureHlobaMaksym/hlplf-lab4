from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxLengthValidator
from django.db import models

from users.constants import MAX_BIO_LENGTH


class User(AbstractUser):
    email = models.EmailField(unique=True)
    bio = models.TextField(
        blank=True,
        validators=[MaxLengthValidator(MAX_BIO_LENGTH)],
    )

    class Meta:
        ordering = ["username"]

    def __str__(self) -> str:
        return self.username
