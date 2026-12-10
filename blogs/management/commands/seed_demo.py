from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from blogs.models import BlogPost

DEMO_PASSWORD = "blog2024demo"

FIRST_POST = {
    "title": "用 Django 搭起第一版博客",
    "offset_days": 6,
    "text": (
        "这个学期第一次认真读完 Django 的官方教程，然后照着做了这个博客。"
        "最难的不是写代码，而是想清楚数据该怎么放：一篇文章要有标题、正文、"
        "发布时间，还要有作者。\n\n"
        "把 owner 做成指向 User 的外键之后，很多事情一下就顺了："
        "登录用户可以发表文章，作者信息可以从文章直接取到，"
        "编辑的时候也能用 owner 判断“这篇是不是你的”。\n\n"
        "下一步想试试把文章分页，再给首页加一个按月的归档。"
    ),
}

SECOND_POST = {
    "title": "在图书馆靠窗的位置读完《代码整洁之道》",
    "offset_days": 1,
    "text": (
        "这本书最打动我的不是那些设计模式，而是开头那句：代码被阅读的次数"
        "远远多于被编写的次数。\n\n"
        "这几天改自己的项目时特别有体会。函数拆小、变量名写清楚，"
        "当时多花五分钟，一周之后回来就能少花半小时。\n\n"
        "番茄钟记录：今天下午在图书馆坐了三个番茄钟，读完第 1—4 章，"
        "顺手把项目里两个又长又绕的视图函数拆开了。"
    ),
}


class Command(BaseCommand):
    help = "创建演示账号（mina / kai）和两篇示例文章；重复执行不会产生重复数据。"

    def add_arguments(self, parser):
        parser.add_argument(
            "--posts-only",
            action="store_true",
            help="只补文章，不创建账号。",
        )

    def handle(self, *args, **options):
        User = get_user_model()

        if not options["posts_only"]:
            mina, created = User.objects.get_or_create(
                username="zhifeng",
                defaults={"is_staff": True, "is_superuser": True,
                          "first_name": "刘志锋", "email": "zhifeng@example.com"},
            )
            if created:
                mina.set_password(DEMO_PASSWORD)
                mina.save()
                self.stdout.write(self.style.SUCCESS("已创建超级用户 zhifeng"))

            kai, created = User.objects.get_or_create(
                username="kai",
                defaults={"email": "kai@example.com"},
            )
            if created:
                kai.set_password(DEMO_PASSWORD)
                kai.save()
                self.stdout.write(self.style.SUCCESS("已创建普通用户 kai"))
        else:
            mina = User.objects.filter(username="zhifeng").first()
            if mina is None:
                self.stderr.write("找不到 zhifeng，请先运行不带参数的 seed_demo。")
                return

        now = timezone.now()
        for item in (FIRST_POST, SECOND_POST):
            if BlogPost.objects.filter(title=item["title"]).exists():
                self.stdout.write(f"已存在，跳过：{item['title']}")
                continue
            BlogPost.objects.create(
                title=item["title"],
                text=item["text"],
                owner=mina,
                date_added=now - timezone.timedelta(days=item["offset_days"]),
            )
            self.stdout.write(self.style.SUCCESS(f"已创建文章：{item['title']}"))

        self.stdout.write(
            self.style.WARNING(
                f"演示账号密码：{DEMO_PASSWORD}（zhifeng 为超级用户，kai 为普通作者）"
            )
        )
