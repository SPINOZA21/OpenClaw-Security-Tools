# 🚀 دليل تثبيت وتشغيل Burp Suite على جهازك

## 📋 المتطلبات الأساسية

### 💻 نظام التشغيل:
- ✅ **Windows 10/11** (64-bit)
- ✅ **macOS 10.15+** (Catalina أو أحدث)
- ✅ **Linux** (Ubuntu 20.04+, Fedora, etc.)

### ⚙️ المواصفات الفنية:
- **المعالج:** Intel Core i5 أو أعلى
- **الذاكرة:** 8GB RAM (16GB موصى به)
- **التخزين:** 1GB مساحة حرة
- **Java:** Java Runtime Environment (JRE) 11+

---

## 🔧 الخطوة 1: تثبيت Java (إذا لم يكن مثبتاً)

### 🪟 على Windows:
1. **اذهب إلى:** https://www.oracle.com/java/technologies/javase-jdk11-downloads.html
2. **نزل** Java 11 أو أحدث
3. **شغّل** الملف .exe واتبع التعليمات
4. **افتح** CMD واكتب `java -version` للتحقق

### 🍎 على macOS:
```bash
# الطريقة 1: باستخدام Homebrew
brew install --cask oracle-jdk

# الطريقة 2: التحميل المباشر
# اذهب إلى موقع Oracle ونزل JDK
```

### 🐧 على Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install openjdk-11-jdk
java -version  # للتحقق
```

---

## 🚀 الخطوة 2: تحميل Burp Suite

### 📥 التحميل:
1. **اذهب إلى:** https://portswigger.net/burp/releases
2. **اختر:** Burp Suite Community Edition (مجاني)
3. **نزل** النسخة المناسبة لنظامك:
   - **Windows:** `burpsuite_community_windows-x64.exe`
   - **macOS:** `burpsuite_community_macos-x64.dmg`
   - **Linux:** `burpsuite_community_linux-x64.sh`

---

## 🔧 الخطوة 3: التثبيت

### 🪟 على Windows:
1. **شغّل** `burpsuite_community_windows-x64.exe`
2. **اتبع** معالج التثبيت
3. **اختر** مجلد التثبيت (مثل `C:\BurpSuite`)
4. **أنشئ** اختصاراً على سطح المكتب

### 🍎 على macOS:
1. **افتح** `burpsuite_community_macos-x64.dmg`
2. **اسحب** Burp Suite إلى مجلد Applications
3. **افتح** Applications وابحث عن Burp Suite
4. **انقر بزر الماوس الأيمن** → Open (لتفادي تحذيرات Gatekeeper)

### 🐧 على Linux:
```bash
# 1. اجعل الملف قابلاً للتنفيذ
chmod +x burpsuite_community_linux-x64.sh

# 2. شغّل الملف
./burpsuite_community_linux-x64.sh

# 3. أو قم بالتثبيت
sudo ./burpsuite_community_linux-x64.sh -i
```

---

## 🎯 الخطوة 4: التشغيل الأولي

### لأول تشغيل:
1. **افتح** Burp Suite من قائمة Start أو Applications
2. **اختر** "Temporary project" للمشروع المؤقت
3. **اختر** "Use Burp defaults" للإعدادات الافتراضية
4. **اضغط** "Start Burp"

### ستظهر لك واجهة Burp Suite الرئيسية:
```
┌─────────────────────────────────┐
│         Burp Suite              │
├─────────────────────────────────┤
│  Dashboard     - لوحة التحكم    │
│  Target        - الهدف          │
│  Proxy         - البروكسي       │
│  Intruder      - المتسلل        │
│  Repeater      - المعيد         │
│  Sequencer     - المتسلسل       │
│  Decoder       - المفكك         │
│  Comparer      - المقارن        │
│  Extender      - الممتد         │
│  Project       - المشروع        │
│  User          - المستخدم       │
└─────────────────────────────────┘
```

---

## 🔧 الخطوة 5: تكوين البروكسي

### 1. في Burp Suite:
1. **اذهب إلى** "Proxy" → "Options"
2. **تأكد من** أن البروكسي يعمل على:
   - **Proxy listener:** 127.0.0.1:8080
   - **Running:** ✓ (علامة صح)

### 2. في المتصفح (Chrome مثالاً):

#### الطريقة 1: إضافة Extension (أسهل):
1. **افتح** Chrome Web Store
2. **ابحث عن** "Proxy SwitchyOmega"
3. **أضف** الإضافة
4. **اضبط** إعدادات البروكسي:
   - Protocol: HTTP
   - Server: 127.0.0.1
   - Port: 8080

#### الطريقة 2: إعدادات النظام:
1. **افتح** Chrome Settings
2. **ابحث عن** "Proxy"
3. **اختر** "Open proxy settings"
4. **اضبط**:
   - Address: 127.0.0.1
   - Port: 8080

---

## 🔐 الخطوة 6: تثبيت شهادة Burp

### لمشاهدة HTTPS:
1. **افتح** المتصفح مع البروكسي المفعل
2. **اذهب إلى** http://burp
3. **اضغط** "CA Certificate" لتنزيل الشهادة
4. **ثبّت** الشهادة في متجر الشهادات:

#### 🪟 على Windows:
1. **انقر نقراً مزدوجاً** على `cacert.der`
2. **اضغط** "Install Certificate"
3. **اختر** "Local Machine" → Next
4. **اختر** "Place all certificates in the following store"
5. **اضغط** "Browse" → اختر "Trusted Root Certification Authorities"
6. **اضغط** OK → Next → Finish

#### 🍎 على macOS:
1. **انقر نقراً مزدوجاً** على `cacert.der`
2. **افتح** Keychain Access
3. **ابحث عن** "PortSwigger" في "System" keychain
4. **انقر نقراً مزدوجاً** على الشهادة
5. **وسّع** "Trust" → اختر "Always Trust"
6. **أدخل** كلمة مرور المسؤول

#### 🐧 على Linux:
```bash
# 1. انسخ الشهادة إلى المجلد المناسب
sudo cp cacert.der /usr/local/share/ca-certificates/burp.crt

# 2. تحديث شهادات النظام
sudo update-ca-certificates

# 3. في Firefox: Settings → Privacy & Security → Certificates → View Certificates → Import
```

---

## 🎯 الخطوة 7: اختبار الإعداد

### للتأكد من أن كل شيء يعمل:
1. **افتح** Burp Suite → "Proxy" → "Intercept" → "Intercept is on"
2. **افتح** المتصفح مع البروكسي المفعل
3. **اذهب إلى** https://example.com
4. **ارجع إلى** Burp Suite - يجب أن ترى الطلبات محجوزة
5. **اضغط** "Forward" لتمرير الطلبات

### إذا رأيت الطلبات: ✅ **كل شيء يعمل!**
### إذا لم ترَ الطلبات: 🔧 **تحقق من الإعدادات**

---

## 🔧 الخطوة 8: تكوين Burp لفحص megapari.com

### 1. إضافة megapari.com إلى Scope:
1. **اذهب إلى** "Target" → "Scope"
2. **اضغط** "Add"
3. **أدخل:** `^https?://megapari\.com.*`
4. **اضغط** OK

### 2. بدء الزحف (Spider):
1. **اذهب إلى** "Target" → "Site map"
2. **انقر بزر الماوس الأيمن** على megapari.com
3. **اختر** "Spider this host"

### 3. بدء الفحص (Scanner):
1. **من** "Site map"
2. **انقر بزر الماوس الأيمن** على megapari.com
3. **اختر** "Actively scan this host"
4. **اضبط** الإعدادات:
   - Scan speed: Medium
   - Insertion points: All
   - Audit items: All

---

## ⚠️ نصائح مهمة للفحص الآمن

### قبل البدء:
1. ✅ **تأكد من الإذن** - لديك إذن كتابي
2. ✅ **اضبط Rate Limiting** - لا تثقل الخادم
3. ✅ **احصر الفحص** - على megapari.com فقط
4. ✅ **سجل الأدلة** - خذ لقطات شاشة

### أثناء الفحص:
1. ⏱️ **استخدم فترات زمنية** - بين الطلبات
2. 🔍 **ابدأ بفحص سلبي** - Passive Scan أولاً
3. 📊 **راقب الأداء** - لا تسبب توقف الخادم
4. 🛑 **توقف إذا طُلب منك** - احترم المالك

### بعد الفحص:
1. 📝 **أنشئ تقريراً** - مع تفاصيل الثغرات
2. 📧 **أبلغ المالك** - بطريقة مهنية
3. 🗑️ **احذف البيانات** - إذا طُلب منك
4. 🔒 **احفظ النسخ الاحتياطية** - من تقريرك

---

## 🚀 بدائل إذا واجهت مشاكل

### إذا لم يعمل Burp Suite:

#### بديل 1: OWASP ZAP (مجاني ومفتوح المصدر)
```bash
# تحميل ZAP
https://www.zaproxy.org/download/

# تشغيل ZAP
./zap.sh  # على Linux/Mac
zap.bat   # على Windows
```

#### بديل 2: استخدام أدوات سطر الأوامر
```bash
# 1. curl لفحص الرؤوس
curl -I https://megapari.com

# 2. nmap لفحص المنافذ
nmap -sV megapari.com

# 3. nikto لفحص الثغرات
nikto -h megapari.com
```

#### بديل 3: أدوات الويب المجانية
1. **securityheaders.com** - رؤوس أمان
2. **ssllabs.com** - فحص SSL
3. **builtwith.com** - تحليل التقنيات
4. **dnsdumpster.com** - فحص DNS

---

## 📞 الدعم والمساعدة

### إذا واجهت مشاكل:

#### مشاكل في التثبيت:
1. **تحقق من Java:** `java -version`
2. **تحقق من الصلاحيات:** Run as Administrator
3. **تحقق من الجدار الناري:** قد يمنع منفذ 8080

#### مشاكل في البروكسي:
1. **تأكد من** أن Burp يعمل على 127.0.0.1:8080
2. **تأكد من** أن المتصفح مضبوط على نفس البروكسي
3. **جرب** إعادة تشغيل Burp والمتصفح

#### مشاكل في الشهادة:
1. **تأكد من** تثبيت الشهادة الصحيحة
2. **جرب** تصفح http://burp للتأكد
3. **تحقق من** أن الشهادة في "Trusted Root"

---

## 🎉 تهانينا! أنت جاهز الآن

### ما يمكنك فعله الآن:
1. **ابدأ فحص** megapari.com (بعد الحصول على إذن)
2. **تعلم المزيد** عن Burp Suite
3. **مارس على** مواقع تدريب آمنة
4. **طور مهاراتك** في الأمن السيبراني

### مواقع للتدريب:
1. **PortSwigger Web Security Academy:** https://portswigger.net/web-security
2. **HackTheBox:** https://www.hackthebox.com
3. **TryHackMe:** https://tryhackme.com
4. **OWASP Juice Shop:** https://owasp.org/www-project-juice-shop/

---
*تم إنشاء هذا الدليل في 13 أبريل 2026*
*للأغراض التعليمية والأمنية فقط*
*يجب الحصول على إذن كتابي قبل أي فحص*