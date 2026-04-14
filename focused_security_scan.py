#!/usr/bin/env python3
import json
import subprocess

print("🎯 فحص أمني مركز لـ Genmotions.com")
print("=" * 60)

# البيانات الأساسية
supabase_url = "https://uprondbfnraoqttzrwps.supabase.co"
anon_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVwcm9uZGJmbnJhb3F0dHpyd3BzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk3Mjc0MTYsImV4cCI6MjA4NTMwMzQxNn0.QP5zytyzpaYMJJzF7Yy-EmNRREDNdqLl_QrDW7EsNQQ"

print("\n🔍 1. فحص التعرض والملفات العامة")
print("-" * 40)

# فحص الملفات المعرضة
exposed_files = [
    "/.env",
    "/.env.production",
    "/.env.local",
    "/config.js",
    "/config.json",
    "/api/config",
    "/admin",
    "/phpinfo.php",
    "/test",
    "/debug",
    "/.git/config",
    "/.svn/entries",
    "/.DS_Store",
    "/package.json",
    "/composer.json",
    "/docker-compose.yml",
    "/nginx.conf",
    "/webpack.config.js",
    "/robots.txt",
    "/sitemap.xml"
]

vulnerabilities_found = []

for file in exposed_files:
    cmd = ["curl", "-s", "-I", f"https://genmotions.com{file}", "-w", " HTTP %{http_code}", "--max-time", "5"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "200" in result.stdout or "403" in result.stdout or "401" in result.stdout:
            print(f"⚠️  ملف معرض: {file} - {result.stdout.split('HTTP/')[1].split()[0] if 'HTTP/' in result.stdout else 'موجود'}")
            vulnerabilities_found.append(f"ملف معرض: {file}")
        elif "301" in result.stdout or "302" in result.stdout:
            print(f"ℹ️  إعادة توجيه: {file}")
    except:
        pass

print("\n🔍 2. فحص رؤوس الأمان")
print("-" * 40)

cmd = ["curl", "-s", "-I", "https://genmotions.com", "-w", " HTTP %{http_code}"]
result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)

security_headers = {
    "Strict-Transport-Security": "مفقود",
    "Content-Security-Policy": "مفقود",
    "X-Frame-Options": "مفقود",
    "X-Content-Type-Options": "مفقود",
    "Referrer-Policy": "مفقود",
    "Permissions-Policy": "مفقود",
    "X-XSS-Protection": "مفقود"
}

for header in security_headers.keys():
    if header in result.stdout:
        security_headers[header] = "موجود"
    else:
        vulnerabilities_found.append(f"رأس أمان مفقود: {header}")

for header, status in security_headers.items():
    print(f"{header}: {status}")

print("\n🔍 3. فحص CORS والسياسات")
print("-" * 40)

# اختبار CORS
cors_test = subprocess.run([
    "curl", "-s", "-X", "OPTIONS", "https://genmotions.com",
    "-H", "Origin: https://evil.com",
    "-H", "Access-Control-Request-Method: POST",
    "-w", " HTTP %{http_code}"
], capture_output=True, text=True, timeout=10)

if "Access-Control-Allow-Origin" in cors_test.stdout and "*" in cors_test.stdout:
    print("⚠️  CORS ضعيف: Access-Control-Allow-Origin: *")
    vulnerabilities_found.append("CORS ضعيف: يسمح بجميع المصادر (*)")
else:
    print("✅ CORS محمي بشكل جيد")

print("\n🔍 4. فحص معلومات Supabase المسربة")
print("-" * 40)

# البحث عن معلومات Supabase في الكود المصدري
print("🔎 البحث في الكود المصدري عن معلومات حساسة...")

# جلب الصفحة الرئيسية
cmd = ["curl", "-s", "https://genmotions.com"]
result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)

# البحث عن معلومات حساسة
sensitive_patterns = [
    ("مفتاح Supabase", r'eyJhbGciOiJ[^\s"\']*'),
    ("عنوان Supabase", r'https://[a-z0-9]+\.supabase\.co'),
    ("معرف المشروع", r'[a-z0-9]{20}'),
    ("كلمات مرور", r'password["\']?\s*:\s*["\'][^"\']+["\']'),
    ("رموز وصول", r'access_token["\']?\s*:\s*["\'][^"\']+["\']'),
    ("رموز سرية", r'secret["\']?\s*:\s*["\'][^"\']+["\']'),
    ("مفاتيح API", r'api_key["\']?\s*:\s*["\'][^"\']+["\']'),
]

import re
for pattern_name, pattern in sensitive_patterns:
    matches = re.findall(pattern, result.stdout, re.IGNORECASE)
    if matches:
        print(f"⚠️  {pattern_name} وجد: {len(matches)} تطابق")
        for match in matches[:3]:  # عرض أول 3 فقط
            print(f"   • {match[:50]}...")
        vulnerabilities_found.append(f"{pattern_name} مسرب في الكود المصدري")

print("\n🔍 5. فحص نقاط نهاية API غير محمية")
print("-" * 40)

# نقاط نهاية API للاختبار
api_endpoints = [
    "/api",
    "/api/v1",
    "/api/v2",
    "/graphql",
    "/graphql/v1",
    "/rest",
    "/rest/v1",
    "/admin/api",
    "/internal/api",
    "/~api",
    "/~api/analytics"
]

for endpoint in api_endpoints:
    cmd = ["curl", "-s", f"https://genmotions.com{endpoint}", "-w", " HTTP %{http_code}", "--max-time", "5"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        status = result.stdout.split('HTTP ')[-1].strip() if 'HTTP ' in result.stdout else "Unknown"
        
        if status.startswith("2"):  # 200, 201, etc.
            if "<!doctype html>" not in result.stdout.lower():
                print(f"⚠️  نقطة نهاية API مكشوفة: {endpoint} - HTTP {status}")
                vulnerabilities_found.append(f"نقطة نهاية API مكشوفة: {endpoint}")
            else:
                print(f"ℹ️  {endpoint}: إعادة توجيه إلى HTML")
        elif status.startswith("4") and status != "404":
            print(f"ℹ️  {endpoint}: HTTP {status} (محظور/غير مصرح)")
        elif status == "404":
            pass  # لا تعرض الـ 404
    except:
        pass

print("\n🔍 6. فحص SQL Injection الأساسي")
print("-" * 40)

# اختبارات SQLi أساسية
test_params = [
    "' OR '1'='1",
    "' OR '1'='1' --",
    "' UNION SELECT NULL--",
    "1' AND SLEEP(5)--",
    "1' OR '1'='1"
]

# نقاط نهاية محتملة للحقن
injection_points = [
    "/api/user?id=",
    "/api/profile?user=",
    "/api/data?query="
]

for point in injection_points:
    for param in test_params:
        url = f"https://genmotions.com{point}{param}"
        cmd = ["curl", "-s", url, "-w", " HTTP %{http_code}", "--max-time", "10"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            if "error" in result.stdout.lower() and ("sql" in result.stdout.lower() or "syntax" in result.stdout.lower()):
                print(f"⚠️  مؤشر SQL Injection: {point}")
                vulnerabilities_found.append(f"مؤشر SQL Injection في: {point}")
                break
        except:
            pass

print("\n🔍 7. فحص معلومات النظام والنسخ")
print("-" * 40)

# البحث عن معلومات النسخ
version_files = [
    "/package.json",
    "/composer.json",
    "/README.md",
    "/CHANGELOG.md",
    "/version",
    "/VERSION.txt"
]

for file in version_files:
    cmd = ["curl", "-s", f"https://genmotions.com{file}", "-w", " HTTP %{http_code}", "--max-time", "5"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        if "200" in result.stdout:
            print(f"⚠️  ملف نسخة مكشوف: {file}")
            vulnerabilities_found.append(f"معلومات النسخة مكشوفة في: {file}")
            
            # عرض معلومات النسخة إذا وجدت
            content = result.stdout.split('HTTP')[0]
            if "version" in content.lower():
                import re
                version_match = re.search(r'"version"\s*:\s*"([^"]+)"', content)
                if version_match:
                    print(f"   • النسخة: {version_match.group(1)}")
    except:
        pass

print("\n" + "=" * 60)
print("📊 تقرير الثغرات والمعلومات المسربة")
print("=" * 60)

if vulnerabilities_found:
    print(f"⚠️  تم العثور على {len(vulnerabilities_found)} ثغرة/معلومة مسربة:")
    for i, vuln in enumerate(vulnerabilities_found, 1):
        print(f"{i}. {vuln}")
    
    print("\n🔴 التصنيف حسب الخطورة:")
    
    critical = []
    high = []
    medium = []
    low = []
    
    for vuln in vulnerabilities_found:
        if any(keyword in vuln.lower() for keyword in ['مفتاح', 'token', 'secret', 'password', 'api_key']):
            critical.append(vuln)
        elif any(keyword in vuln.lower() for keyword in ['sql injection', 'cors', 'ملف معرض', 'رأس أمان']):
            high.append(vuln)
        elif any(keyword in vuln.lower() for keyword in ['نسخة', 'نقطة نهاية']):
            medium.append(vuln)
        else:
            low.append(vuln)
    
    if critical:
        print("\n🔴 حرجة:")
        for vuln in critical:
            print(f"   • {vuln}")
    
    if high:
        print("\n🟠 عالية:")
        for vuln in high:
            print(f"   • {vuln}")
    
    if medium:
        print("\n🟡 متوسطة:")
        for vuln in medium:
            print(f"   • {vuln}")
    
    if low:
        print("\n🟢 منخفضة:")
        for vuln in low:
            print(f"   • {vuln}")
    
    print("\n💡 توصيات الإصلاح:")
    print("1. إزالة المفاتيح والرموز السرية من الكود المصدري")
    print("2. تطبيق رؤوس أمان كاملة (CSP, HSTS, etc.)")
    print("3. تأمين نقاط نهاية API بالتحقق من الصلاحيات")
    print("4. إعداد CORS بشكل صحيح (عدم استخدام *)")
    print("5. حماية الملفات الحساسة من الوصول العام")
    print("6. إخفاء معلومات النسخ والبيانات الفنية")
    
else:
    print("✅ لم يتم العثور على ثغرات واضحة أو معلومات مسربة")
    print("💡 نصائح للفحص المتقدم:")
    print("1. اختبار صلاحيات الوصول (تتصعيد الصلاحيات)")
    print("2. اختبار ثغرات الحقن المتقدمة")
    print("3. اختبار إدارة الجلسات")
    print("4. اختبار تخزين الملفات والتحميل")
    print("5. اختبار واجهات الإدارة")

print("\n" + "=" * 60)
print("⚠️  ملاحظة أمنية مهمة:")
print("-" * 60)
print("1. هذا الفحص هو فحص أولي فقط")
print("2. بعض 'الثغرات' قد تكون ميزات مقصودة")
print("3. تأكد من الحصول على إذن قبل اختبار أي موقع")
print("4. اتبع مبادئ الإفصاح المسؤول عند الإبلاغ عن الثغرات")
print("5. المعلومات الحساسة التي تم العثور عليها يجب حمايتها فورًا")