# 📡 توثيق API — Django Match Tracker

> توثيق شامل لجميع نقاط النهاية (Endpoints) المتاحة في المشروع.

---

## 📋 المحتويات

- [نظرة عامة](#-نظرة-عامة)
- [معلومات الاتصال الأساسية](#-معلومات-الاتصال-الأساسية)
- [نقاط النهاية المتاحة](#-نقاط-النهاية-المتاحة)
- [واجهة الأدمن](#-واجهة-الأدمن-admin-api)
- [نموذج البيانات](#-نموذج-البيانات-match)
- [أمثلة عملية](#-أمثلة-عملية)
- [توسعة API باستخدام Django REST Framework](#-توسعة-api-باستخدام-django-rest-framework)
- [رموز الحالة HTTP](#-رموز-الحالة-http)

---

## 🌐 نظرة عامة

يعمل المشروع حالياً كـ **Web Application** تقليدي يُقدّم صفحات HTML مُصيّرة من جانب الخادم (Server-Side Rendering). يتضمن التوثيق:

1. **Endpoints الحالية** — الصفحات والمسارات المتاحة الآن
2. **Admin API** — واجهة إدارة Django المدمجة
3. **توسعة مستقبلية** — كيفية إضافة REST API باستخدام `djangorestframework`

---

## 🔗 معلومات الاتصال الأساسية

```
Base URL (Development):  http://127.0.0.1:8000
Base URL (Production):   https://your-domain.com
Content-Type:            text/html (الحالي) | application/json (مستقبلاً)
Authentication:          Session-based (Django Admin)
```

---

## 📍 نقاط النهاية المتاحة

### 1. الصفحة الرئيسية — قائمة المباريات

```
GET /
```

**الوصف:** يعرض جدول HTML بجميع مباريات ريال مدريد مرتبة من الأحدث للأقدم.

**المعاملات:** لا توجد

**الاستجابة:** صفحة HTML

| الحقل | النوع | الوصف |
|-------|-------|-------|
| `matches` | QuerySet | قائمة بجميع المباريات مرتبة بـ `-match_date` |

**مثال الطلب:**
```http
GET http://127.0.0.1:8000/ HTTP/1.1
Host: 127.0.0.1:8000
Accept: text/html
```

**رمز الحالة:** `200 OK`

**الناتج:** صفحة HTML تحتوي جدول بالمباريات

```html
<!-- مثال على الناتج -->
<table class="table table-dark table-bordered text-center">
  <thead>
    <tr>
      <th>المنافس</th>
      <th>النتيجة</th>
      <th>التاريخ</th>
      <th>البطولة</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>برشلونة</td>
      <td class="text-warning fw-bold">3-1</td>
      <td>2024-10-26</td>
      <td>الدوري الإسباني</td>
    </tr>
  </tbody>
</table>
```

---

### 2. لوحة الإدارة

```
GET  /admin/
POST /admin/login/
GET  /admin/logout/
```

**الوصف:** صفحة الدخول للوحة إدارة Django.

**المعاملات (POST):**

| المعامل | النوع | مطلوب | الوصف |
|---------|-------|--------|-------|
| `username` | string | ✅ | اسم المستخدم |
| `password` | string | ✅ | كلمة المرور |
| `csrfmiddlewaretoken` | string | ✅ | رمز CSRF الخاص بالجلسة |

**رموز الحالة:**

| الرمز | المعنى |
|-------|--------|
| `200 OK` | تحميل الصفحة بنجاح |
| `302 Redirect` | تسجيل دخول ناجح (يُعيد التوجيه للوحة) |
| `403 Forbidden` | بيانات دخول خاطئة |

---

## 🔧 واجهة الأدمن (Admin API)

توفّر لوحة إدارة Django واجهة كاملة لإدارة البيانات عبر المسارات التالية:

### إدارة المباريات (Match)

| الطريقة | المسار | الوصف |
|---------|--------|-------|
| `GET` | `/admin/blog/match/` | عرض قائمة المباريات |
| `GET` | `/admin/blog/match/add/` | نموذج إضافة مباراة |
| `POST` | `/admin/blog/match/add/` | حفظ مباراة جديدة |
| `GET` | `/admin/blog/match/<id>/change/` | نموذج تعديل مباراة |
| `POST` | `/admin/blog/match/<id>/change/` | حفظ التعديلات |
| `POST` | `/admin/blog/match/<id>/delete/` | حذف مباراة |

**مثال — إضافة مباراة (POST):**

```http
POST /admin/blog/match/add/ HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/x-www-form-urlencoded
Cookie: sessionid=<your-session-id>

opponent=برشلونة&result=3-1&match_date=2024-10-26&competition=الدوري+الإسباني&csrfmiddlewaretoken=<token>
```

---

## 🗄️ نموذج البيانات (Match)

### تعريف النموذج

```python
# blog/models.py
class Match(models.Model):
    opponent    = models.CharField(max_length=100)   # اسم الخصم
    result      = models.CharField(max_length=50)    # النتيجة
    match_date  = models.DateField()                 # تاريخ المباراة
    competition = models.CharField(max_length=100)   # اسم البطولة
```

### جدول الحقول التفصيلي

| الحقل | نوع Python | نوع SQL | الطول | مطلوب | الوصف |
|-------|-----------|---------|-------|--------|-------|
| `id` | int | INTEGER | — | تلقائي | المعرّف الأساسي |
| `opponent` | str | VARCHAR | 100 | ✅ | اسم الفريق الخصم |
| `result` | str | VARCHAR | 50 | ✅ | النتيجة مثل `3-1` أو `2-2` |
| `match_date` | date | DATE | — | ✅ | تاريخ المباراة `YYYY-MM-DD` |
| `competition` | str | VARCHAR | 100 | ✅ | اسم البطولة أو الدوري |

### تمثيل JSON للمباراة

```json
{
  "id": 1,
  "opponent": "برشلونة",
  "result": "3-1",
  "match_date": "2024-10-26",
  "competition": "الدوري الإسباني"
}
```

### اسم الجدول في قاعدة البيانات

```sql
-- Django يُنشئ الجدول تلقائياً باسم: blog_match
SELECT * FROM blog_match;

-- مثال على استعلامات SQL المقابلة
SELECT * FROM blog_match ORDER BY match_date DESC;
INSERT INTO blog_match (opponent, result, match_date, competition) 
       VALUES ('برشلونة', '3-1', '2024-10-26', 'الدوري الإسباني');
UPDATE blog_match SET result = '4-1' WHERE id = 1;
DELETE FROM blog_match WHERE id = 1;
```

---

## 💡 أمثلة عملية

### استعلامات Django ORM

```python
# استيراد النموذج
from blog.models import Match

# جلب جميع المباريات
Match.objects.all()

# ترتيب من الأحدث للأقدم (كما في views.py)
Match.objects.all().order_by('-match_date')

# البحث عن مباريات بطولة معينة
Match.objects.filter(competition="الدوري الإسباني")

# البحث عن مباريات ضد خصم معين
Match.objects.filter(opponent__icontains="برشلونة")

# عدد المباريات
Match.objects.count()

# آخر مباراة
Match.objects.order_by('-match_date').first()

# مباريات بعد تاريخ معين
from datetime import date
Match.objects.filter(match_date__gte=date(2024, 1, 1))

# إنشاء مباراة جديدة
match = Match.objects.create(
    opponent="بايرن ميونخ",
    result="2-0",
    match_date=date(2024, 11, 5),
    competition="دوري أبطال أوروبا"
)

# تعديل مباراة
match = Match.objects.get(id=1)
match.result = "4-1"
match.save()

# حذف مباراة
Match.objects.get(id=1).delete()
```

---

## 🚀 توسعة API باستخدام Django REST Framework

لإضافة REST API JSON كاملة للمشروع، اتبع الخطوات التالية:

### الخطوة 1 — تثبيت المكتبة

```bash
pip install djangorestframework
```

### الخطوة 2 — تحديث `settings.py`

```python
INSTALLED_APPS = [
    ...
    'rest_framework',
    'blog',
]
```

### الخطوة 3 — إنشاء Serializer

أنشئ ملف `blog/serializers.py`:

```python
from rest_framework import serializers
from .models import Match

class MatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Match
        fields = ['id', 'opponent', 'result', 'match_date', 'competition']
```

### الخطوة 4 — إنشاء API Views

في `blog/views.py`، أضف:

```python
from rest_framework import generics
from .serializers import MatchSerializer

class MatchListCreateAPI(generics.ListCreateAPIView):
    queryset = Match.objects.all().order_by('-match_date')
    serializer_class = MatchSerializer

class MatchDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Match.objects.all()
    serializer_class = MatchSerializer
```

### الخطوة 5 — إضافة المسارات في `blog/urls.py`

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='blog-home'),
    path('api/matches/', views.MatchListCreateAPI.as_view(), name='api-matches'),
    path('api/matches/<int:pk>/', views.MatchDetailAPI.as_view(), name='api-match-detail'),
]
```

### نقاط النهاية بعد الإضافة

| الطريقة | المسار | الوصف |
|---------|--------|-------|
| `GET` | `/api/matches/` | جلب جميع المباريات |
| `POST` | `/api/matches/` | إضافة مباراة جديدة |
| `GET` | `/api/matches/<id>/` | جلب مباراة بالمعرّف |
| `PUT` | `/api/matches/<id>/` | تعديل مباراة كاملة |
| `PATCH` | `/api/matches/<id>/` | تعديل حقول محددة |
| `DELETE` | `/api/matches/<id>/` | حذف مباراة |

### مثال على استجابة `GET /api/matches/`

```json
[
  {
    "id": 3,
    "opponent": "مانشستر سيتي",
    "result": "1-1",
    "match_date": "2024-11-20",
    "competition": "دوري أبطال أوروبا"
  },
  {
    "id": 2,
    "opponent": "بايرن ميونخ",
    "result": "2-0",
    "match_date": "2024-11-05",
    "competition": "دوري أبطال أوروبا"
  },
  {
    "id": 1,
    "opponent": "برشلونة",
    "result": "3-1",
    "match_date": "2024-10-26",
    "competition": "الدوري الإسباني"
  }
]
```

### مثال على `POST /api/matches/`

**الطلب:**
```http
POST /api/matches/ HTTP/1.1
Content-Type: application/json

{
  "opponent": "ليفربول",
  "result": "2-1",
  "match_date": "2024-12-10",
  "competition": "دوري أبطال أوروبا"
}
```

**الاستجابة (`201 Created`):**
```json
{
  "id": 4,
  "opponent": "ليفربول",
  "result": "2-1",
  "match_date": "2024-12-10",
  "competition": "دوري أبطال أوروبا"
}
```

---

## 📊 رموز الحالة HTTP

| الرمز | الاسم | الحالة |
|-------|-------|--------|
| `200` | OK | الطلب نجح |
| `201` | Created | تم إنشاء المورد بنجاح |
| `204` | No Content | تم الحذف بنجاح |
| `302` | Found | إعادة توجيه (بعد تسجيل الدخول) |
| `400` | Bad Request | بيانات الطلب غير صحيحة |
| `403` | Forbidden | غير مصرح بالوصول |
| `404` | Not Found | المورد غير موجود |
| `500` | Internal Server Error | خطأ في الخادم |

---

## 🔒 الأمان والمصادقة

### الوضع الحالي

| الميزة | الوضع |
|--------|-------|
| CSRF Protection | ✅ مفعّل (Django Middleware) |
| Session Authentication | ✅ للأدمن |
| Public Access | ✅ الصفحة الرئيسية مفتوحة |

### ملاحظات أمنية هامة

> ⚠️ **للإنتاج:**
> - غيّر `SECRET_KEY` في `settings.py` واحفظه في متغيرات البيئة
> - اضبط `DEBUG = False`
> - حدّد `ALLOWED_HOSTS` بنطاقك الفعلي
> - استخدم HTTPS

```python
# settings.py — للإنتاج
import os
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com']
```

---

## 📂 ملفات المشروع المرتبطة بـ API

| الملف | الدور |
|-------|-------|
| `blog/models.py` | تعريف نموذج `Match` |
| `blog/views.py` | منطق معالجة الطلبات |
| `blog/urls.py` | تعريف المسارات |
| `myproject/urls.py` | المسارات الرئيسية |
| `myproject/settings.py` | إعدادات المشروع |
| `blog/templates/blog/home.html` | قالب العرض HTML |

---

> 📌 **ملاحظة:** هذا المشروع يعمل حالياً كـ Django Template Application. لتفعيل REST API الكاملة، راجع قسم [توسعة API](#-توسعة-api-باستخدام-django-rest-framework).
