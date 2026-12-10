from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """新增 / 编辑文章共用的表单：只暴露 title 和 text。

    owner 由视图根据当前登录用户决定，date_added 由模型默认值决定，
    所以这两个字段都不交给用户填写，避免越权。
    """

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "field-input", "placeholder": "给文章起个标题"}
            ),
            "text": forms.Textarea(
                attrs={"class": "field-input field-textarea", "rows": 14,
                       "placeholder": "想写点什么？"}
            ),
        }
        error_messages = {
            "title": {"required": "标题不能为空。"},
            "text": {"required": "正文不能为空。"},
        }
