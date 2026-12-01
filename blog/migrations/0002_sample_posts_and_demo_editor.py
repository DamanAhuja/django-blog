from django.contrib.auth.hashers import make_password
from django.db import migrations

from blog.demo import DEMO_PASSWORD, DEMO_USER

POSTS = [
    ("Why I show my projects running", "A screenshot shows what a project looked like once.\n\nA running project lets people try it."),
    ("Hello from Django", "This blog runs on Django and saves its posts in SQLite.\n\nLeave a comment below, or log in to the admin and edit this post."),
]
ALLOWED = [("post", "view"), ("post", "add"), ("post", "change"), ("comment", "view")]


def add(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    for title, body in POSTS:
        Post.objects.create(title=title, body=body)

    ContentType = apps.get_model("contenttypes", "ContentType")
    Permission = apps.get_model("auth", "Permission")
    User = apps.get_model("auth", "User")
    editor = User.objects.create(username=DEMO_USER, password=make_password(DEMO_PASSWORD), is_staff=True)
    for model, action in ALLOWED:
        # Django adds permissions after all the migrations, so the ones needed here are made now.
        kind, _ = ContentType.objects.get_or_create(app_label="blog", model=model)
        permission, _ = Permission.objects.get_or_create(
            content_type=kind, codename=f"{action}_{model}", defaults={"name": f"Can {action} {model}"})
        editor.user_permissions.add(permission)


class Migration(migrations.Migration):
    dependencies = [
        ("blog", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]
    operations = [migrations.RunPython(add, migrations.RunPython.noop)]
