# 📦 دليل التثبيت الكامل — Django Match Tracker

> دليل خطوة بخطوة لتثبيت وتشغيل المشروع على أي بيئة تشغيل.

---

## 📋 المحتويات

- [المتطلبات المسبقة](#-المتطلبات-المسبقة)
- [التثبيت على Windows](#-التثبيت-على-windows)
- [التثبيت على Linux / macOS](#-التثبيت-على-linux--macos)
- [إعداد قاعدة البيانات](#-إعداد-قاعدة-البيانات)
- [إنشاء حساب الأدمن](#-إنشاء-حساب-الأدمن)
- [تشغيل السيرفر](#-تشغيل-السيرفر)
- [إضافة بيانات تجريبية](#-إضافة-بيانات-تجريبية)
- [حل المشكلات الشائعة](#-حل-المشكلات-الشائعة)
- [الإعدادات البيئية](#-الإعدادات-البيئية)
- [نشر المشروع للإنتاج](#-نشر-المشروع-للإنتاج)

---

## ✅ المتطلبات المسبقة

قبل البدء، تأكد من توافر ما يلي:

| المتطلب | الإصدار الأدنى | رابط التنزيل |
|---------|--------------|-------------|
| Python | 3.10+ | https://www.python.org/downloads/ |
| pip | مثبّت مع Python | — |
| Git *(اختياري)* | أي إصدار | https://git-scm.com/ |

### التحقق من التثبيت

```bash
python --version
# يجب أن يظهر: Python 3.10.x أو أعلى

pip --version
# يجب أن يظهر: pip 23.x.x أو أعلى
```

---

## 🪟 التثبيت على Windows

### الخطوة 1 — تنزيل المشروع

```powershell
# باستخدام Git
git clone <repository-url>
cd "django_match\my_django_blog"

# أو إذا لديك الملفات مباشرة
cd "e:\New folder (3)\project\django_match\my_django_blog"
```

### الخطوة 2 — إنشاء البيئة الافتراضية (Virtual Environment)

```powershell
python -m venv venv
```

### الخطوة 3 — تفعيل البيئة الافتراضية

```powershell
venv\Scripts\activate
```

> ستلاحظ ظهور `(venv)` في بداية سطر الأوامر، مما يعني أن البيئة مفعّلة.

### الخطوة 4 — تثبيت المتطلبات

```powershell
pip install django==6.0.1
```

للتحقق من التثبيت:

```powershell
python -m django --version
# يجب أن يظهر: 6.0.1
```

---

## 🐧 التثبيت على Linux / macOS

### الخطوة 1 — تنزيل المشروع

```bash
git clone <repository-url>
cd django_match/my_django_blog
```

### الخطوة 2 — إنشاء وتفعيل البيئة الافتراضية

```bash
python3 -m venv venv
source venv/bin/activate
```

### الخطوة 3 — تثبيت المتطلبات

```bash
pip install django==6.0.1
```

---

## 🗄️ إعداد قاعدة البيانات

يستخدم المشروع **SQLite3** وهو مدمج مع Python ولا يحتاج تثبيتاً إضافياً.

### تطبيق Migrations

```bash
python manage.py migrate
```

الناتج المتوقع:

```
Operations to perform:
  Apply all migrations: admin, auth, blog, contenttypes, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying blog.0001_initial... OK
  Applying sessions.0001_initial... OK
```

> ✅ سيتم إنشاء ملف `db.sqlite3` تلقائياً في مجلد المشروع.

### في حالة التعديل على النماذج (Models)

إذا أجريت تغييرات على `models.py`، نفّذ:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 👤 إنشاء حساب الأدمن

```bash
python manage.py createsuperuser
```

ستُطلب منك البيانات التالية:

```
Username (leave blank to use 'user'): admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

> ⚠️ اختر كلمة مرور قوية تحتوي على أحرف وأرقام ورموز.

---

## 🚀 تشغيل السيرفر

```bash
python manage.py runserver
```

الناتج المتوقع:

```
Django version 6.0.1, using settings 'myproject.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### الروابط المتاحة بعد التشغيل

| الرابط | الوصف |
|--------|-------|
| `http://127.0.0.1:8000/` | الصفحة الرئيسية — جدول المباريات |
| `http://127.0.0.1:8000/admin/` | لوحة إدارة Django |

### تشغيل على منفذ مختلف

```bash
python manage.py runserver 8080
# أو للسماح بالوصول من شبكة محلية
python manage.py runserver 0.0.0.0:8000
```

---

## ⚽ إضافة بيانات تجريبية

### عبر لوحة الإدارة (الطريقة الأسهل)

1. اذهب إلى `http://127.0.0.1:8000/admin/`
2. سجّل الدخول باسم المستخدم وكلمة المرور التي أنشأتها
3. اضغط على **"Matchs"**
4. اضغط **"Add Match"**
5. أدخل البيانات:
   - **الخصم**: مثل `برشلونة`
   - **النتيجة**: مثل `3-1`
   - **تاريخ المباراة**: مثل `2024-10-26`
   - **البطولة**: مثل `الدوري الإسباني`
6. اضغط **"Save"**

### عبر Django Shell (للمطورين)

```bash
python manage.py shell
```

```python
from blog.models import Match
from datetime import date

Match.objects.create(
    opponent="برشلونة",
    result="3-1",
    match_date=date(2024, 10, 26),
    competition="الدوري الإسباني"
)

Match.objects.create(
    opponent="بايرن ميونخ",
    result="2-0",
    match_date=date(2024, 11, 5),
    competition="دوري أبطال أوروبا"
)

Match.objects.create(
    opponent="مانشستر سيتي",
    result="1-1",
    match_date=date(2024, 11, 20),
    competition="دوري أبطال أوروبا"
)

print(f"تم إضافة {Match.objects.count()} مباريات بنجاح!")
exit()
```

---

## 🔧 حل المشكلات الشائعة

### ❌ `ModuleNotFoundError: No module named 'django'`

**السبب:** البيئة الافتراضية غير مفعّلة.

**الحل:**
```powershell
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# ثم أعد تثبيت Django
pip install django==6.0.1
```

---

### ❌ `django.db.utils.OperationalError: no such table: blog_match`

**السبب:** لم يتم تطبيق الـ migrations.

**الحل:**
```bash
python manage.py migrate
```

---

### ❌ `Error: That port is already in use.`

**السبب:** المنفذ 8000 مشغول بعملية أخرى.

**الحل:**
```bash
# تشغيل على منفذ آخر
python manage.py runserver 8080

# أو إيقاف العملية المشغولة (Windows)
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

---

### ❌ `TemplateDoesNotExist: blog/home.html`

**السبب:** `APP_DIRS` غير مفعّل أو مسار القالب خاطئ.

**التحقق:** تأكد أن في `settings.py`:
```python
TEMPLATES = [
    {
        'APP_DIRS': True,  # يجب أن تكون True
        ...
    }
]
```

وأن ملف القالب موجود في:
```
blog/templates/blog/home.html
```

---

### ❌ صفحة الأدمن تظهر بدون CSS

**السبب:** الـ static files غير محمّلة في وضع التطوير.

**التحقق:** تأكد أن `DEBUG = True` في `settings.py` وأن `django.contrib.staticfiles` موجود في `INSTALLED_APPS`.

---

## ⚙️ الإعدادات البيئية

الإعدادات الأساسية موجودة في `myproject/settings.py`:

```python
# وضع التطوير — لا تضع True في الإنتاج
DEBUG = True

# مفتاح سري — غيّره في الإنتاج
SECRET_KEY = 'django-insecure-...'

# قاعدة البيانات
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# المنطقة الزمنية
TIME_ZONE = 'UTC'
# غيّرها حسب موقعك:
# TIME_ZONE = 'Asia/Riyadh'   # السعودية
# TIME_ZONE = 'Africa/Cairo'  # مصر
```

---

## 🌐 نشر المشروع للإنتاج

### متطلبات الإنتاج الأساسية

```bash
pip install gunicorn whitenoise
```

### تعديلات `settings.py` للإنتاج

```python
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # للـ static files
    ...
]

STATIC_ROOT = BASE_DIR / 'staticfiles'
```

### جمع الـ Static Files

```bash
python manage.py collectstatic
```

### تشغيل مع Gunicorn

```bash
gunicorn myproject.wsgi:application --bind 0.0.0.0:8000
```

---

## 📁 هيكل الملفات بعد التثبيت

```
my_django_blog/
├── manage.py
├── db.sqlite3              ← تم إنشاؤه بعد migrate
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── blog/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── migrations/
    │   ├── 0001_initial.py
    │   └── __init__.py
    └── templates/
        └── blog/
            └── home.html
```

---

## ✅ قائمة التحقق النهائية

- [ ] Python 3.10+ مثبّت
- [ ] البيئة الافتراضية منشأة ومفعّلة
- [ ] Django 6.0.1 مثبّت
- [ ] `python manage.py migrate` نُفِّذ بنجاح
- [ ] حساب superuser تم إنشاؤه
- [ ] السيرفر يعمل على `http://127.0.0.1:8000/`
- [ ] الصفحة الرئيسية تعرض الجدول
- [ ] لوحة الإدارة تعمل على `/admin/`

---

> 💡 **نصيحة:** لحفظ المتطلبات للمشاركة مع الآخرين:
> ```bash
> pip freeze > requirements.txt
> ```
> وللتثبيت من الملف لاحقاً:
> ```bash
> pip install -r requirements.txt
> ```
