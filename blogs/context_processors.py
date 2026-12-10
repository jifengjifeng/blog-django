from django.conf import settings


def blog_author(request):
    """把 settings.BLOG_AUTHOR 注入所有模板，改一处即可全站生效。"""
    return {"author": settings.BLOG_AUTHOR}
