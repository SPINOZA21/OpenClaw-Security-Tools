# 🔍 فحص Subdomains: mercilaayoune.com
**التاريخ:** 13 أبريل 2026  
**الوقت:** 09:48 UTC  
**الممتحن:** OpenClaw Security Assistant

## 🎯 ملخص النتائج

### ✅ **Subdomains النشطة:**

#### 1. **www.mercilaayoune.com** ✅
- **الحالة:** نشط (HTTP/2 200)
- **نفس محتوى:** mercilaayoune.com الرئيسي
- **التقنيات:** HTML ثابت، Tailwind CSS، Google Fonts

#### 2. **mail.mercilaayoune.com** ✅
- **الحالة:** نشط (HTTP/2 301 → 200)
- **التوجيه:** `/roundcube/`
- **التطبيق:** **Roundcube Webmail**
- **الإصدار:** غير محدد (يحتاج فحص)
- **الأمان:** 
  - HSTS مفعل
  - X-Frame-Options: sameorigin
  - HttpOnly cookies
  - noindex, nofollow

#### 3. **smtp.mercilaayoune.com** ✅
- **الحالة:** نشط (HTTP/2 301)
- **التوجيه:** `/roundcube` (نفس mail)
- **ملاحظة:** قد يكون مجرد alias لـ mail

#### 4. **pop.mercilaayoune.com** ✅
- **الحالة:** نشط (HTTP/2 301)
- **التوجيه:** `/roundcube` (نفس mail)
- **ملاحظة:** قد يكون مجرد alias لـ mail

#### 5. **imap.mercilaayoune.com** ✅
- **الحالة:** نشط (HTTP/2 301)
- **التوجيه:** `/roundcube` (نفس mail)
- **ملاحظة:** قد يكون مجرد alias لـ mail

### ❌ **Subdomains غير النشطة:**
(جميعها لا تستجيب أو connection timeout)

1. ftp.mercilaayoune.com
2. admin.mercilaayoune.com
3. panel.mercilaayoune.com
4. cpanel.mercilaayoune.com
5. webmail.mercilaayoune.com
6. test.mercilaayoune.com
7. dev.mercilaayoune.com
8. staging.mercilaayoune.com
9. api.mercilaayoune.com
10. blog.mercilaayoune.com
11. shop.mercilaayoune.com
12. store.mercilaayoune.com
13. app.mercilaayoune.com
14. mobile.mercilaayoune.com
15. m.mercilaayoune.com
16. old.mercilaayoune.com
17. new.mercilaayoune.com
18. beta.mercilaayoune.com
19. alpha.mercilaayoune.com
20. demo.mercilaayoune.com
21. secure.mercilaayoune.com
22. vpn.mercilaayoune.com
23. remote.mercilaayoune.com
24. intranet.mercilaayoune.com
25. portal.mercilaayoune.com
26. dashboard.mercilaayoune.com
27. control.mercilaayoune.com
28. manager.mercilaayoune.com
29. direct.mercilaayoune.com
30. directadmin.mercilaayoune.com
31. plesk.mercilaayoune.com
32. whm.mercilaayoune.com
33. crm.mercilaayoune.com
34. erp.mercilaayoune.com
35. help.mercilaayoune.com
36. support.mercilaayoune.com
37. status.mercilaayoune.com
38. monitor.mercilaayoune.com
39. stats.mercilaayoune.com
40. analytics.mercilaayoune.com
41. track.mercilaayoune.com
42. logs.mercilaayoune.com
43. backup.mercilaayoune.com
44. db.mercilaayoune.com
45. mysql.mercilaayoune.com
46. mssql.mercilaayoune.com
47. postgres.mercilaayoune.com
48. mongodb.mercilaayoune.com
49. redis.mercilaayoune.com
50. elastic.mercilaayoune.com
51. kibana.mercilaayoune.com
52. grafana.mercilaayoune.com
53. prometheus.mercilaayoune.com
54. jenkins.mercilaayoune.com
55. git.mercilaayoune.com
56. svn.mercilaayoune.com
57. hg.mercilaayoune.com
58. cvs.mercilaayoune.com
59. dns.mercilaayoune.com
60. ns1.mercilaayoune.com
61. ns2.mercilaayoune.com
62. mx1.mercilaayoune.com
63. mx2.mercilaayoune.com
64. owa.mercilaayoune.com
65. exchange.mercilaayoune.com
66. autodiscover.mercilaayoune.com
67. lync.mercilaayoune.com
68. sharepoint.mercilaayoune.com
69. teams.mercilaayoune.com
70. skype.mercilaayoune.com
71. voip.mercilaayoune.com
72. pbx.mercilaayoune.com
73. meet.mercilaayoune.com
74. zoom.mercilaayoune.com
75. jitsi.mercilaayoune.com
76. bigbluebutton.mercilaayoune.com

## 🎯 **تحليل الأمان:**

### 🔴 **نقاط الضعف الحرجة:**

#### 1. **Roundcube Webmail Exposure** ⚠️
- **الموقع:** mail.mercilaayoune.com/roundcube/
- **المخاطر:**
  - واجهة بريد إلكتروني مكشوفة للعامة
  - قد تكون بوابة لهجمات Brute Force
  - قد تكشف عن عناوين البريد الإلكتروني للموظفين
- **الخطورة:** متوسطة إلى عالية

#### 2. **Multiple Mail Aliases** ⚠️
- smtp.mercilaayoune.com → roundcube
- pop.mercilaayoune.com → roundcube  
- imap.mercilaayoune.com → roundcube
- **المشكلة:** تكشف عن بنية البريد الإلكتروني الداخلية

#### 3. **No Subdomain Enumeration Protection** ⚠️
- لا يوجد حماية ضد فحص subdomains
- يمكن اكتشاف جميع الخدمات بسهولة

### 🟡 **نقاط الضعف المتوسطة:**

#### 1. **Lack of Rate Limiting** على Roundcube
- قد يكون عرضة لهجمات Brute Force
- لا يوجد CAPTCHA مرئي (يحتاج فحص)

#### 2. **Information Disclosure** عبر subdomains
- تكشف عن بنية الخدمات الداخلية
- تساعد المهاجمين على رسم خريطة البنية التحتية

### 🟢 **نقاط القوة:**

#### 1. **أمان Roundcube جيد:**
- HSTS مفعل على جميع subdomains
- X-Frame-Options: sameorigin
- HttpOnly cookies
- noindex, nofollow

#### 2. **HTTPS Enforcement:**
- جميع subdomains تستخدم HTTPS
- إعادة توجيه HTTP → HTTPS

## 💰 **قيمة Bug Bounty المحتملة:**

### **Roundcube Exposure:** $200 - $800
- **اعتماداً على:** إمكانية الوصول، وجود ثغرات في Roundcube، حساسية البيانات

### **Subdomain Enumeration:** $100 - $300
- **اعتماداً على:** اكتشاف خدمات غير معروفة، معلومات حساسة

### **Mail Infrastructure Disclosure:** $150 - $500
- **اعتماداً على:** كمية المعلومات المسربة، حساسية البنية التحتية

## 🛠️ **التوصيات الأمنية:**

### 1. **تأمين Roundcube:**
```apache
# إضافة Rate Limiting
LimitRequestBody 102400
LimitXMLRequestBody 102400

# إضافة CAPTCHA
# استخدام reCAPTCHA أو hCaptcha

# تقييد الوصول بـ IP
Order deny,allow
Deny from all
Allow from 192.168.1.0/24
```

### 2. **إخفاء Mail Subdomains:**
- إزالة التوجيه من smtp/pop/imap إلى roundcube
- استخدام subdomain واحد فقط للبريد
- حجب subdomains غير المستخدمة

### 3. **تحسين إعدادات DNS:**
```dns
; إخفاء سجلات الخدمات الداخلية
mail.mercilaayoune.com. IN A 192.168.1.10  ; داخلي فقط
*.mercilaayoune.com.    IN CNAME mercilaayoune.com.  ; حجب wildcard
```

### 4. **إضافة WAF لـ Roundcube:**
- ModSecurity مع قواعد محددة
- حماية ضد SQL Injection, XSS
- كشف ومكافحة Brute Force

### 5. **مراقبة Logs:**
```bash
# مراقبة محاولات الدخول الفاشلة
grep "authentication failed" /var/log/roundcube/errors.log
grep "Invalid password" /var/log/roundcube/errors.log
```

## 🔍 **خطوات الفحص التالية:**

### 1. **فحص Roundcube:**
- فحص الإصدار (CVE research)
- اختبار ثغرات SQL Injection
- اختبار XSS في حقول الدخول
- اختبار Brute Force protection

### 2. **فحص عميق لـ Subdomains:**
- استخدام أدوات متقدمة (subfinder, amass)
- فحص DNS records (AXFR, zone transfer)
- فحص سجلات SSL certificates

### 3. **فحص البنية التحتية:**
- فحص open ports على subdomains النشطة
- فحص services والتعرف عليها
- فحص الإصدارات والثغرات المعروفة

## 📊 **الخلاصة:**

**✅ المكتشفات الرئيسية:**
1. **Roundcube Webmail مكشوف** للعامة
2. **بنية البريد الإلكتروني** مسربة عبر subdomains متعددة
3. **لا حماية** ضد subdomain enumeration

**🎯 أولويات الفحص:**
1. **Roundcube Security Assessment** - أعلى أولوية
2. **Mail Infrastructure Mapping** - مهم
3. **Subdomain Deep Scan** - متوسط الأهمية

**⚠️ تحذير:** هذا الفحص أولي. يوصى بفحص أعمق باستخدام أدوات متخصصة.
