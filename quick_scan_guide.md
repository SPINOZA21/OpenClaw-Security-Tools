# 🚀 دليل الفحص السريع - كيف سأفحص المواقع

## 📋 خطوات الفحص الأساسية

### 🔍 المرحلة 1: الاستطلاع (5 دقائق)

#### 1. فحص DNS والمعلومات:
```bash
# فحص الاتصال الأساسي
curl -I http://example.com

# فحص SSL/TLS
curl -I https://example.com

# فحص معلومات الخادم
curl -I http://example.com | grep -i "server:"
```

#### 2. فحص الرؤوس الأمنية:
```bash
# رؤوس الأمان المهمة
curl -I http://example.com | grep -iE "(content-security-policy|x-frame-options|x-content-type-options|strict-transport-security|referrer-policy)"
```

### 🌐 المرحلة 2: الفحص النشط (10 دقائق)

#### 1. فحص الملفات الشائعة:
```bash
# robots.txt
curl http://example.com/robots.txt

# sitemap.xml
curl http://example.com/sitemap.xml

# ملفات حساسة
curl -I http://example.com/.env
curl -I http://example.com/config.php
curl -I http://example.com/admin/
```

#### 2. فحص صفحات الخطأ:
```bash
# صفحات غير موجودة
curl http://example.com/404-test-page
curl http://example.com/test-error-page.php

# تحليل الأخطاء
curl http://example.com/nonexistent-page.html | grep -i "error\|warning\|notice"
```

### 🎯 المرحلة 3: اختبار الثغرات (10 دقائق)

#### 1. فحص SQL Injection الأساسي:
```bash
# اختبار معلمات GET
curl "http://example.com/page.php?id=1'"
curl "http://example.com/page.php?id=1\""
curl "http://example.com/page.php?id=1 OR 1=1"
```

#### 2. فحص XSS الأساسي:
```bash
# اختبار حقن JavaScript
curl "http://example.com/search?q=<script>alert(1)</script>"
curl "http://example.com/search?q=\" onerror=\"alert(1)"
```

#### 3. فحص تسريب المعلومات:
```bash
# البحث عن معلومات في الصفحات
curl http://example.com | grep -iE "(password|username|email|database|config|api key)"
```

### 📊 المرحلة 4: التحليل والتقرير (5 دقائق)

#### 1. جمع النتائج:
```bash
# حفظ النتائج في ملف
curl -I http://example.com > scan_results.txt
curl http://example.com/robots.txt >> scan_results.txt
```

#### 2. تحليل النتائج:
- ✅ الرؤوس الأمنية الموجودة
- ❌ الرؤوس الأمنية المفقودة
- ⚠️ الملفات المكشوفة
- 🔍 الثغرات المحتملة

#### 3. إنشاء التقرير:
```markdown
# تقرير فحص أمني
## الموقع: example.com
## التاريخ: 2026-04-13

### النتائج:
1. ✅ HSTS: غير مفعل
2. ❌ CSP: غير موجود
3. ⚠️ ملفات مكشوفة: robots.txt, sitemap.xml
4. 🔍 ثغرات محتملة: XSS في صفحة البحث
```

## 🛠️ الأدوات المستخدمة

### 1. أدوات سطر الأوامر:
- **curl** - فحص HTTP/HTTPS
- **wget** - تحميل المحتوى
- **grep** - البحث في النتائج

### 2. أدوات Python (سأنشئها):
- **محلل الرؤوس** - تحليل رؤوس HTTP
- **مكتشف الثغرات** - فحص تلقائي
- **منشئ التقارير** - تنسيقات متعددة

### 3. مواقع ويب خارجية:
- **securityheaders.com** - رؤوس الأمان
- **ssllabs.com** - فحص SSL
- **builtwith.com** - تحليل التقنيات

## ⚠️ التحذيرات الأمنية

### قبل البدء:
1. ✅ **تأكد من الإذن** - موافقة مالك الموقع
2. ✅ **التزم بالنطاق** - الموقع المصرح به فقط
3. ✅ **لا تخريب** - فحص غير مدمر فقط

### أثناء الفحص:
1. ⏱️ **استخدم فترات زمنية** - بين الطلبات
2. 📊 **سجل كل شيء** - النتائج والأخطاء
3. 🛑 **توقف إذا طُلب منك** - احترم المالك

### بعد الفحص:
1. 📝 **أنشئ تقريراً** - مع تفاصيل واضحة
2. 📧 **أبلغ المالك** - بطريقة مهنية
3. 🗑️ **احذف البيانات** - إذا طُلب منك

## 🎯 أمثلة عملية

### مثال 1: فحص موقع بسيط
```bash
# 1. فحص الرؤوس
curl -I http://example.com

# 2. فحص robots.txt
curl http://example.com/robots.txt

# 3. فحص صفحات رئيسية
curl http://example.com/
curl http://example.com/about
curl http://example.com/contact
```

### مثال 2: فحص موقع مع ثغرات مقصودة
```bash
# موقع تدريب (testphp.vulnweb.com)
curl -I http://testphp.vulnweb.com
curl http://testphp.vulnweb.com/robots.txt

# اختبار SQL Injection
curl "http://testphp.vulnweb.com/artists.php?artist=1'"

# اختبار XSS
curl "http://testphp.vulnweb.com/search.php?test=<script>alert(1)</script>"
```

### مثال 3: فحص موقع حقيقي (بإذن)
```bash
# 1. فحص أساسي
curl -I https://client-site.com

# 2. فحص SSL
curl -I https://client-site.com --ssl

# 3. فحص الملفات
curl https://client-site.com/robots.txt
curl https://client-site.com/sitemap.xml

# 4. فحص الحماية
curl https://client-site.com/admin/  # قد يعطي 403 أو 404
```

## 📞 الخطوات التالية

### إذا أردت البدء الآن:

#### 1. اختر موقعاً:
- موقع تدريب (مثل testphp.vulnweb.com)
- موقعك الشخصي (إذا كان متاحاً)
- موقع صديق (بإذنه)

#### 2. حدد نطاق الفحص:
- فحص سريع (5-10 دقائق)
- فحص متوسط (15-30 دقيقة)
- فحص شامل (30-60 دقيقة)

#### 3. ابدأ الفحص:
- أرسل لي رابط الموقع
- حدد نوع الفحص المطلوب
- سأبدأ العمل فوراً

#### 4. احصل على النتائج:
- تقرير مفصل
- قائمة بالثغرات
- توصيات الإصلاح
- أدلة وبراهين

---
*تم إنشاء هذا الدليل في 13 أبريل 2026*
*للأغراض التعليمية والأمنية فقط*
*يجب الحصول على إذن كتابي قبل أي فحص*