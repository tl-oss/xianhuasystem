# 鲜花花卉商城系统

基于 Python Django 和 MySQL 开发的鲜花商城系统，适合毕业设计演示使用。

## 功能特点

### 普通用户功能
- 用户注册、登录、个人信息管理
- 浏览鲜花商品，按分类和关键词搜索
- 查看商品详情和用户评价
- 购物车管理（添加、修改数量、删除）
- 提交订单（支持普通订单和预订订单）
- 查看和管理自己的订单
- 订单完成后评价商品

### 管理员功能
- 登录后台管理系统
- 商品分类管理（增删改查）
- 商品信息管理（增删改查、图片上传）
- 订单处理（查看详情、更新状态）
- 查看用户信息
- 查看用户评价
- 数据统计页面（销售额、订单数、热销商品等）

## 技术栈

- **后端**: Python 3.11 + Django 4.2.7
- **数据库**: MySQL 8.0+
- **前端**: HTML5 + CSS3 + JavaScript + Bootstrap 5.3
- **图片处理**: Pillow 10.1.0

## 环境要求

- Python 3.8+
- MySQL 5.7+ 或 8.0+
- Windows / Linux / macOS 系统

## 安装步骤

### 1. 准备 MySQL 数据库

首先确保你已经安装了 MySQL，并且创建了数据库：

```sql
-- 登录 MySQL
mysql -u root -p

-- 输入密码后执行（密码：111111）
CREATE DATABASE flower_shop CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. 激活虚拟环境

**Windows 系统 (PowerShell)**:
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows 系统 (CMD)**:
```cmd
venv\Scripts\activate.bat
```

**Linux / macOS 系统**:
```bash
source venv/bin/activate
```

### 3. 安装依赖

如果虚拟环境中还没有安装依赖，请执行：

```bash
pip install -r requirements.txt
```

### 4. 数据库迁移

执行以下命令创建数据库表：

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. 创建超级管理员

```bash
python manage.py createsuperuser
```

按照提示输入用户名、邮箱和密码。这个账号可以登录 Django 原生后台和自定义管理后台。

### 6. 启动开发服务器

```bash
python manage.py runserver
```

### 7. 访问网站

- **前台首页**: http://127.0.0.1:8000/
- **管理后台**: http://127.0.0.1:8000/admin-panel/
- **Django 原生后台**: http://127.0.0.1:8000/admin/

## 项目结构

```
鲜花花卉商城系统/
├── venv/                    # 虚拟环境目录
├── flower_shop/             # 项目主配置目录
│   ├── __init__.py
│   ├── settings.py          # 项目配置文件
│   ├── urls.py              # 主路由配置
│   └── wsgi.py
├── shop/                    # 商城应用（商品、订单、购物车）
│   ├── models.py            # 数据模型
│   ├── views.py             # 视图函数
│   ├── forms.py             # 表单定义
│   ├── urls.py              # 路由配置
│   ├── admin.py             # Django后台配置
│   └── context_processors.py
├── accounts/                # 用户账户应用
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── admin_panel/             # 管理员后台应用
│   ├── views.py
│   └── urls.py
├── templates/               # 模板文件目录
│   ├── base.html            # 前台基础模板
│   ├── shop/                # 商城页面模板
│   ├── accounts/            # 用户页面模板
│   └── admin_panel/         # 后台管理模板
├── static/                  # 静态文件目录
│   ├── css/style.css
│   ├── js/main.js
│   └── images/
├── media/                   # 上传文件目录
├── manage.py                # Django管理脚本
├── requirements.txt         # 依赖包列表
└── README.md                # 项目说明文档
```

## 数据库模型说明

### 主要数据表

1. **user** - 用户表
   - 扩展 Django 默认用户，增加手机号、地址、头像字段

2. **category** - 商品分类表
   - 分类名称、描述、图片

3. **flower** - 鲜花商品表
   - 商品名称、分类、价格、库存、描述、图片、是否推荐、销量

4. **cart** - 购物车表
   - 用户、商品、数量

5. **order** - 订单表
   - 订单号、用户、总金额、状态、订单类型、收货信息、预订日期、备注

6. **order_item** - 订单明细表
   - 订单、商品、数量、单价

7. **review** - 商品评价表
   - 用户、商品、订单、评分、评价内容

## 使用说明

### 前台用户操作流程

1. **注册账号**: 点击右上角"注册"，填写信息完成注册
2. **浏览商品**: 在首页或分类页浏览鲜花商品
3. **搜索商品**: 使用顶部搜索框按关键词搜索
4. **查看详情**: 点击商品卡片查看详情和评价
5. **加入购物车**: 在商品详情页点击"加入购物车"
6. **结算订单**: 在购物车页面点击"去结算"，填写收货信息
7. **查看订单**: 在个人中心查看订单状态
8. **评价商品**: 订单完成后可以对商品进行评价

### 管理员操作流程

1. **登录后台**: 使用超级管理员账号登录 /admin-panel/
2. **添加分类**: 在"分类管理"中添加商品分类
3. **添加商品**: 在"商品管理"中添加鲜花商品，上传图片
4. **处理订单**: 在"订单管理"中查看订单并更新状态
5. **查看数据**: 在"数据概览"页面查看销售统计数据

## 毕业设计演示建议

1. **数据库准备**: 提前创建好测试数据（3-5个分类，10-15个商品）
2. **截图展示**:
   - 首页展示
   - 商品列表页（分类筛选、搜索功能）
   - 商品详情页（图片、描述、评价）
   - 购物车页面
   - 订单结算页面
   - 用户个人中心
   - 管理后台数据概览页面
   - 商品管理、订单管理页面

3. **功能演示流程**:
   - 打开首页 → 浏览商品 → 搜索商品
   - 查看商品详情 → 加入购物车
   - 注册/登录 → 结算订单
   - 登录后台 → 处理订单 → 查看统计

## 常见问题

### 1. MySQL 连接失败

检查 settings.py 中的数据库配置：
- 数据库名: flower_shop
- 用户名: root
- 密码: 111111
- 主机: localhost
- 端口: 3306

确保 MySQL 服务已启动。

### 2. 图片无法显示

确保 media 目录存在，并且 settings.py 中正确配置了 MEDIA_URL 和 MEDIA_ROOT。

### 3. 静态文件 404

确保 settings.py 中 STATICFILES_DIRS 配置正确。

## 开发者说明

本项目为毕业设计演示项目，仅供学习和参考使用。

**作者**: 毕业设计
**版本**: 1.0
**最后更新**: 2024年
