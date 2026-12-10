# 个人博客（Django · Project 3）

Python 程序设计课程 Project 3 的提交仓库：一个用 Django 写的个人博客。
任何人打开首页都能读到作者介绍和全部文章；登录后的作者可以发表文章；**一篇文章只有作者本人能修改**。

![首页](report/figs/fig-homepage.png)

## 功能与作业要求的对应关系

| 作业要求 | 实现位置 |
| --- | --- |
| 首页介绍作者、按日期列出全部文章 | `blogs/views.py: index` + `templates/blogs/index.html` |
| 文章全文对所有人可见 | `blogs/views.py: post_detail` + `templates/blogs/post_detail.html` |
| 一篇文章 = 一条 `BlogPost` 记录（title / text / date_added / owner） | `blogs/models.py` |
| 两个独立表单：发表、编辑 | `blogs/forms.py` + `views.new_post` / `views.edit_post` |
| 发表时作者记为当前用户 | `views.new_post` 里的 `post.owner = request.user` |
| 编辑时载入原值并更新同一条记录 | `views.edit_post` 里的 `BlogPostForm(request.POST, instance=post)` |
| 只有作者能改，他人修改被拒绝 | `views.edit_post` 里比对 `post.owner_id`，不等则返回 403 |
| 用两个账号 + 未登录会话演示四条规则 | `blogs/tests.py` 的 5 个用例；报告第 4 节的截图 |

## 本人做了什么

- **数据模型与迁移**：`BlogPost` 四个字段 + `owner` 外键，`Meta.ordering = ["-date_added"]` 让首页默认最新在前；`date_added` 用 `default=timezone.now`，便于在后台补录旧日期。
- **视图与权限**：四个视图 `index` / `post_detail` / `new_post` / `edit_post`；发表时在服务端覆盖 `owner`，编辑前比对 `owner_id`，不符返回 403。
- **表单与模板**：`BlogPostForm` 只暴露 `title`、`text` 两个字段；五个模板（base / index / post_detail / post_form / forbidden）与一份手写 CSS，无任何 CDN 依赖。
- **后台与数据准备**：admin 注册并配置列表字段、筛选与搜索；两篇初始文章在 admin 里录入，账号用 `seed_demo` 命令一键重建。
- **测试与文档**：5 个 `TestCase` 覆盖四条访问规则；本 README 与 `report/` 下的实验报告（LaTeX + PDF）。
- **参考资料**：Django 5.2 官方文档、课程 week07 课件（Git/GitHub/报告规范）、课程 Project 3 作业说明。

## 快速开始

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo      # 可选：创建演示账号和两篇示例文章
python manage.py runserver
```

浏览器打开 <http://127.0.0.1:8000/>。

演示账号（`seed_demo` 创建）：

| 账号 | 密码 | 说明 |
| --- | --- | --- |
| `zhifeng` | `blog2024demo` | 超级用户，也是两篇示例文章的作者 |
| `kai` | `blog2024demo` | 普通作者，用来演示“改别人的文章被拒绝” |

## 按作业流程从零开始（不跑种子命令）

作业要求“创建超级用户并在后台录入两篇文章”，手动做一遍就是下面三步：

1. `python manage.py createsuperuser` 创建自己的账号；
2. `python manage.py runserver` 后打开 <http://127.0.0.1:8000/admin/>，
   在“用户”里再建一个账号（例如 kai），用于演示越权；
3. 在“博客文章 → 增加文章”里录入两篇短文，作者选自己。
   想演示“按日期排序”，可以在“发布时间”里把其中一篇改早几天。

## 目录结构

```
blog-project/
  manage.py
  requirements.txt
  Blog/                     项目配置（settings / urls / wsgi / asgi）
  blogs/                    博客应用
    models.py               BlogPost
    forms.py                BlogPostForm（只暴露 title、text）
    views.py                index / post_detail / new_post / edit_post
    urls.py                 四条路由
    admin.py                后台注册
    tests.py                5 个访问规则测试
    context_processors.py   把作者信息注入所有模板
    management/commands/seed_demo.py
    templates/blogs/        base / index / post_detail / post_form / forbidden
    static/blogs/style.css  手写样式，无外部依赖
  report/                   实验报告（LaTeX 源码 + 插图 + 编译好的 PDF）
```

## 改成你自己的信息

首页的作者名、一句话签名和自我介绍都写在 `Blog/settings.py` 的 `BLOG_AUTHOR` 里，改这一处即可全站生效：

```python
BLOG_AUTHOR = {
    "name": "你的名字",
    "headline": "在代码与生活之间，留下一点记录",
    "bio": "……",
}
```

## 测试

```bash
python manage.py test blogs
```

五个用例覆盖：游客可读、游客被要求登录、作者发表后 owner 正确、作者可改自己的文章、
他人修改被 403 拒绝且数据不变。

## 实验报告

`report/main.tex` 是基于 [Experiment-Report-Template-SZU](https://github.com/ChaoFan996/Experiment-Report-Template-SZU)
改写的实验报告，`report/main.pdf` 是编译好的版本，`report/figs/` 是截图。

在 Overleaf 上编译：

1. 新建项目，上传 `report/main.tex` 和整个 `report/figs/` 目录；
2. Menu → Compiler 选择 **XeLaTeX**；
3. 编译即可（中文字体自动在 Noto Serif CJK SC 与 SimSun 之间选择，两边都能跑）。

本机编译：

```bash
cd report
xelatex main.tex
xelatex main.tex        # 跑两遍，让图、表编号与交叉引用稳定
```

## 说明

- 数据库用 SQLite，`db.sqlite3` 是运行产物，已加入 `.gitignore`；
- `DEBUG = True`、`SECRET_KEY` 有默认值，仅用于本地开发与课程演示；
- 样式没有引入任何 CDN，断网也能正常显示。
