from django.db import models


class FriendshipStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    ACCEPTED = "accepted", "Accepted"
    DECLINED = "declined", "Declined"


class PostOrderingField(models.TextChoices):
    CREATED_AT = "created_at", "Created at"
    UPDATED_AT = "updated_at", "Updated at"
    LIKES_COUNT = "likes_count", "Likes count"
    COMMENTS_COUNT = "comments_count", "Comments count"


class SortDirection(models.TextChoices):
    ASC = "asc", "Ascending"
    DESC = "desc", "Descending"
