from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class BlogAccessTests(TestCase):
    """覆盖作业里的四条访问规则。"""

    @classmethod
    def setUpTestData(cls):
        cls.author = User.objects.create_user("zhifeng", password="pw-author-123")
        cls.other = User.objects.create_user("kai", password="pw-other-123")
        cls.post = BlogPost.objects.create(
            title="第一篇测试文章",
            text="这篇文章对所有人公开。",
            owner=cls.author,
        )

    def test_guest_can_read_homepage_and_post(self):
        response = self.client.get(reverse("blogs:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.post.title)

        detail = self.client.get(self.post.get_absolute_url())
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, "这篇文章对所有人公开。")

    def test_guest_is_sent_to_login_to_post(self):
        response = self.client.get(reverse("blogs:new_post"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        response = self.client.get(reverse("blogs:edit_post", args=[self.post.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_author_can_create_a_post_and_owns_it(self):
        self.client.force_login(self.author)
        response = self.client.post(
            reverse("blogs:new_post"),
            {"title": "新文章", "text": "正文内容"},
        )
        self.assertEqual(response.status_code, 302)

        created = BlogPost.objects.get(title="新文章")
        self.assertEqual(created.owner, self.author)

    def test_author_can_edit_own_post(self):
        self.client.force_login(self.author)
        response = self.client.post(
            reverse("blogs:edit_post", args=[self.post.pk]),
            {"title": "改过的标题", "text": "改过的正文"},
        )
        self.assertEqual(response.status_code, 302)

        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "改过的标题")
        self.assertEqual(BlogPost.objects.count(), 1)

    def test_other_user_cannot_edit_someone_elses_post(self):
        self.client.force_login(self.other)
        response = self.client.post(
            reverse("blogs:edit_post", args=[self.post.pk]),
            {"title": "被篡改的标题", "text": "被篡改的正文"},
        )
        self.assertEqual(response.status_code, 403)

        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "第一篇测试文章")
        self.assertEqual(self.post.owner, self.author)
