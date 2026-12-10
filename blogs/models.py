from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone


class BlogPost(models.Model):
    """一篇文章 = 数据库里的一条 BlogPost 记录。"""

    title = models.CharField("标题", max_length=200)
    text = models.TextField("正文")
    # 默认取创建时刻，但在 admin 里可以改，方便补录旧文章
    date_added = models.DateTimeField("发布时间", default=timezone.now)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="作者",
        on_delete=models.CASCADE,
        related_name="blog_posts",
    )

    class Meta:
        ordering = ["-date_added"]  # 新文章在前
        verbose_name = "文章"
        verbose_name_plural = "文章"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blogs:post_detail", kwargs={"post_id": self.pk})

    @property
    def summary(self):
        """首页列表用的摘要：取正文前 110 个字符。"""
        plain = " ".join(self.text.split())
        return plain[:110] + ("…" if len(plain) > 110 else "")
