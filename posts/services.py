from posts.models import Comment, Post
from users.models import User


def create_post(*, author: User, title: str, content: str, is_published: bool = True) -> Post:
    return Post.objects.create(
        author=author,
        title=title.strip(),
        content=content.strip(),
        is_published=is_published,
    )


def create_comment(*, author: User, post: Post, content: str) -> Comment:
    return Comment.objects.create(
        author=author,
        post=post,
        content=content.strip(),
    )
