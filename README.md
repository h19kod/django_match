# ⚽ Django Match Tracker — نتائج ريال مدريد

<p align="center">
  <img src="https://img.shields.io/badge/Django-6.0.1-green?style=for-the-badge&logo=django" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Database-SQLite3-lightgrey?style=for-the-badge&logo=sqlite" />
  <img src="https://img.shields.io/badge/UI-Bootstrap%205-purple?style=for-the-badge&logo=bootstrap" />
</p>

> تطبيق ويب مبني بـ Django لعرض وإدارة نتائج مباريات ريال مدريد — يدعم واجهة عربية كاملة بتصميم داكن.

---

## 📋 المحتويات

- [نظرة عامة](#-نظرة-عامة)
- [المميزات](#-المميزات)
- [هيكل المشروع](#-هيكل-المشروع)
- [المتطلبات](#-المتطلبات)
- [التثبيت السريع](#-التثبيت-السريع)
- [الاستخدام](#-الاستخدام)
- [لوحة الإدارة](#-لوحة-الإدارة)
- [نموذج البيانات](#-نموذج-البيانات)
- [التقنيات المستخدمة](#-التقنيات-المستخدمة)
- [المساهمة](#-المساهمة)

---

## 🌟 نظرة عامة

**Django Match Tracker** هو تطبيق ويب بسيط وفعّال يتيح لك:
- عرض نتائج مباريات ريال مدريد في جدول تفاعلي
- إضافة وتعديل وحذف المباريات عبر لوحة إدارة Django
- واجهة مستخدم عربية بالكامل تدعم الاتجاه من اليمين لليسار (RTL)

---

## ✨ المميزات

- **عرض المباريات** — جدول يعرض الخصم، النتيجة، التاريخ، والبطولة
- **ترتيب تلقائي** — المباريات مرتبة من الأحدث للأقدم
- **لوحة إدارة كاملة** — إضافة وتعديل وحذف المباريات بدون كتابة كود
- **واجهة RTL** — دعم كامل للغة العربية مع Bootstrap 5 RTL
- **تصميم داكن** — واجهة Dark Mode أنيقة

---

## 📁 هيكل المشروع

```
django_match/
└── my_django_blog/
    ├── manage.py
    ├── db.sqlite3
    ├── myproject/                  # إعدادات المشروع الرئيسي
    │   ├── settings.py
    │   ├── urls.py
    │   ├── wsgi.py
    │   └── asgi.py
    └── blog/                       # تطبيق المباريات
        ├── models.py               # نموذج Match
        ├── views.py                # عرض قائمة المباريات
        ├── urls.py                 # مسارات التطبيق
        ├── admin.py                # تسجيل النموذج في الأدمن
        ├── migrations/             # ملفات قاعدة البيانات
        └── templates/
            └── blog/
                └── home.html       # الصفحة الرئيسية
```

---

## 📦 المتطلبات

| المتطلب | الإصدار |
|---------|---------|
| Python  | 3.10+   |
| Django  | 6.0.1   |
| pip     | أحدث إصدار |

---

## ⚡ التثبيت السريع

```bash
# 1. استنساخ المشروع
git clone <repository-url>
cd django_match/my_django_blog

# 2. إنشاء البيئة الافتراضية وتفعيلها
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 3. تثبيت Django
pip install django==6.0.1

# 4. تطبيق migrations
python manage.py migrate

# 5. إنشاء مستخدم أدمن
python manage.py createsuperuser

# 6. تشغيل السيرفر
python manage.py runserver
```

> 🌐 افتح المتصفح على: **http://127.0.0.1:8000**

للتوثيق التفصيلي الكامل، راجع [INSTALLATION.md](./INSTALLATION.md)

---

## 🚀 الاستخدام

### عرض المباريات
افتح المتصفح على `http://127.0.0.1:8000` لمشاهدة جدول نتائج المباريات.

### إضافة مباريات
1. اذهب إلى `http://127.0.0.1:8000/admin`
2. سجّل الدخول بحساب الـ superuser
3. اضغط على **"Matchs"** ثم **"Add Match"**
4. أدخل بيانات المباراة واحفظها

---

## 🔧 لوحة الإدارة

| الرابط | الوصف |
|--------|-------|
| `/admin/` | الدخول للوحة الإدارة |
| `/admin/blog/match/` | إدارة المباريات |
| `/admin/blog/match/add/` | إضافة مباراة جديدة |

---

## 🗄️ نموذج البيانات

### `Match`

| الحقل | النوع | الوصف |
|-------|-------|-------|
| `id` | AutoField | معرّف تلقائي |
| `opponent` | CharField(100) | اسم الخصم |
| `result` | CharField(50) | النتيجة (مثال: 2-1) |
| `match_date` | DateField | تاريخ المباراة |
| `competition` | CharField(100) | اسم البطولة |

---

## 🛠️ التقنيات المستخدمة

| التقنية | الاستخدام |
|---------|-----------|
| **Django 6.0.1** | إطار العمل الخلفي |
| **SQLite3** | قاعدة البيانات |
| **Bootstrap 5 RTL** | تصميم الواجهة |
| **Python 3.10+** | لغة البرمجة |

---

## 🤝 المساهمة

1. Fork المشروع
2. أنشئ فرعاً جديداً: `git checkout -b feature/اسم-الميزة`
3. Commit التغييرات: `git commit -m 'إضافة ميزة جديدة'`
4. Push للفرع: `git push origin feature/اسم-الميزة`
5. افتح Pull Request

---

## 📄 الترخيص

هذا المشروع مفتوح المصدر تحت رخصة [MIT](LICENSE).

---

<p align="center">صُنع بـ ❤️ باستخدام Django</p>
