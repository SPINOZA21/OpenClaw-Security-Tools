# 🚀 دليل البدء السريع

## ✅ التثبيت مكتمل!

تم تثبيت 4 أدوات مسح أمني:

### الأدوات المتاحة:
1. **🌐 Mass Website Scanner** - مسح جميع المواقع في قائمة
2. **🔍 Advanced Vulnerability Scanner** - مسح موقع واحد بتفصيل  
3. **🤖 AI Vulnerability Scanner** - مسح منصات الذكاء الاصطناعي
4. **💰 Bug Bounty Automation** - أدوات جمع المعلومات

## 🎯 كيفية الاستخدام:

### الطريقة 1: القائمة التفاعلية
```bash
./run_security_tool.py
```

### الطريقة 2: أوامر مباشرة
```bash
# مسح قائمة مواقع
./run_security_tool.py mass example_sites.txt

# مسح موقع واحد
./run_security_tool.py scan https://example.com

# مسح منصة ذكاء اصطناعي  
./run_security_tool.py ai https://chat.example.com

# جمع معلومات لـ Bug Bounty
./run_security_tool.py recon example.com
```

## 📁 هيكل الملفات:
```
/home/node/.openclaw/workspace/
├── run_security_tool.py      # سكريبت التشغيل الموحد
├── example_sites.txt         # مثال لمواقع للمسح
├── mass_website_scanner/     # أداة المسح الجماعي
├── advanced_vulnerability_scanner/ # أداة المسح المتقدم
├── ai_vulnerability_scanner/ # أداة مسح الذكاء الاصطناعي
└── bug_bounty_automation_scripts/ # أدوات Bug Bounty
```

## ⚠️ تحذيرات:
- احصل على إذن قبل المسح
- التزم بنطاق الاختبار
- لا تجري اختبارات مدمرة
- احترم سياسات الاستخدام

## 🆘 المساعدة:
لعرض معلومات الأدوات:
```bash
./run_security_tool.py
# ثم اختر 5
```

## 🎉 ابدأ الآن!
```bash
# جرب على موقع تجريبي (بإذن)
./run_security_tool.py scan https://example.com
```

**تذكر:** استخدم الأدوات لتحسين الأمان، لا للإضرار.
