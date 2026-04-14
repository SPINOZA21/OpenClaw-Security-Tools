#!/usr/bin/env python3
import json
import subprocess
import time

print("🔍 بدء الفحص الأمني الشامل لـ Genmotions.com")
print("=" * 60)

# بيانات المصادقة
access_token = "eyJhbGciOiJFUzI1NiIsImtpZCI6ImQzYTQxMWQzLTEzNzMtNDRiYS1iNWJjLTI1ZmExZjdkZDVkYSIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJodHRwczovL3Vwcm9uZGJmbnJhb3F0dHpyd3BzLnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwNTE1MjhlMi0yOWY0LTRjNzEtYWFjNi1lZmQ0M2UwYmM3ZTEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzc2MTMwNjA0LCJpYXQiOjE3NzYxMjcwMDQsImVtYWlsIjoic2ltb2FsaTIwMDJAZ21haWwuY29tIiwicGhvbmUiOiIiLCJhcHBfbWV0YWRhdGEiOnsicHJvdmlkZXIiOiJlbWFpbCIsInHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImRpc3BsYXlfbmFtZSI6IkFiZGVsIiwiZW1haWwiOiJzaW1vYWxpMjAwMkBnbWFpbC5jb20iLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwicGhvbmVfdmVyaWZpZWQiOmZhbHNlLCJzdWIiOiIwNTE1MjhlMi0yOWY0LTRjNzEtYWFjNi1lZmQ0M2UwYmM3ZTEifSwicm9sZSI6ImF1dGhlbnRpY2F0ZWQiLCJhYWwiOiJhYWwxIiwiYW1yIjpbeyJtZXRob2QiOiJwYXNzd29yZCIsInRpbWVzdGFtcCI6MTc3NjEyNzAwNH1dLCJzZXNzaW9uX2lkIjoiYmNlYzhlM2MtMTI2Yi00ZjZhLTlkMWEtMDZkMmE2NjYwMjFmIiwiaXNfYW5vbnltb3VzIjpmYWxzZX0.aX2Lkb_U9RpJnnA3BbQbNgfowLCnLDuPFdVpqEC_FppwBG4pYNquTsor-BwDJszgAKRHS66zJyvm_Jq-5Xerxg"
session_id = "a7f5ff3f-4978-453c-987d-94c201d7e808"
supabase_url = "https://uprondbfnraoqttzrwps.supabase.co"
anon_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVwcm9uZGJmbnJhb3F0dHpyd3BzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk3Mjc0MTYsImV4cCI6MjA4NTMwMzQxNn0.QP5zytyzpaYMJJzF7Yy-EmNRREDNdqLl_QrDW7EsNQQ"

# رؤوس HTTP
auth_headers = [
    "-H", "Authorization: Bearer " + access_token,
    "-H", "apikey: " + anon_key,
    "-H", "Content-Type: application/json"
]

cookie_headers = [
    "-H", "Cookie: session-id=" + session_id,
    "-H", "Content-Type: application/json"
]

def run_curl(cmd, description):
    print(f"\n🔍 {description}")
    print("-" * 40)
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        
        if result.returncode == 0:
            output = result.stdout
            if " HTTP " in output:
                parts = output.rsplit(" HTTP ", 1)
                response = parts[0]
                http_code = parts[1]
            else:
                response = output
                http_code = "Unknown"
            
            print(f"📊 الحالة: HTTP {http_code}")
            
            # تحليل الاستجابة
            if response.strip():
                try:
                    data = json.loads(response)
                    print("✅ استجابة JSON:")
                    
                    # البحث عن معلومات حساسة
                    sensitive_info = []
                    def find_sensitive(obj, path=""):
                        if isinstance(obj, dict):
                            for key, value in obj.items():
                                new_path = f"{path}.{key}" if path else key
                                # البحث عن معلومات حساسة
                                if any(sensitive in key.lower() for sensitive in [
                                    'password', 'token', 'secret', 'key', 'auth', 
                                    'credential', 'private', 'session', 'cookie',
                                    'email', 'phone', 'address', 'credit', 'card',
                                    'ssn', 'id', 'identifier', 'ip', 'location'
                                ]):
                                    sensitive_info.append(f"{new_path}: {value}")
                                find_sensitive(value, new_path)
                        elif isinstance(obj, list):
                            for i, item in enumerate(obj):
                                find_sensitive(item, f"{path}[{i}]")
                    
                    find_sensitive(data)
                    
                    if sensitive_info:
                        print("⚠️  معلومات حساسة وجدت:")
                        for info in sensitive_info[:10]:  # عرض أول 10 فقط
                            print(f"   • {info}")
                        if len(sensitive_info) > 10:
                            print(f"   • ... و {len(sensitive_info) - 10} أكثر")
                    
                    # عرض عينة من البيانات
                    print(f"📋 عينة البيانات: {json.dumps(data, indent=2)[:300]}...")
                    
                except json.JSONDecodeError:
                    # البحث عن معلومات حساسة في النص
                    lower_response = response.lower()
                    sensitive_keywords = [
                        'password', 'token', 'secret', 'key', 'auth',
                        'email', 'phone', 'credit', 'card', 'ssn'
                    ]
                    
                    found_sensitive = []
                    for keyword in sensitive_keywords:
                        if keyword in lower_response:
                            # العثور على السياق
                            idx = lower_response.find(keyword)
                            start = max(0, idx - 50)
                            end = min(len(response), idx + 50)
                            context = response[start:end]
                            found_sensitive.append(f"{keyword}: ...{context}...")
                    
                    if found_sensitive:
                        print("⚠️  معلومات حساسة في النص:")
                        for item in found_sensitive[:5]:
                            print(f"   • {item}")
                    
                    if len(response) > 500:
                        print(f"📝 استجابة نصية (طويلة): {response[:200]}...")
                    else:
                        print(f"📝 استجابة نصية: {response}")
            else:
                print("📭 استجابة فارغة")
                
        else:
            print(f"❌ خطأ: {result.stderr[:200]}")
            
    except subprocess.TimeoutExpired:
        print("⏰ انتهت المهلة")
    except Exception as e:
        print(f"💥 خطأ: {e}")
    
    return result.stdout if 'result' in locals() else ""

print("\n" + "=" * 60)
print("المرحلة 1: فحص واجهات برمجة تطبيقات Supabase")
print("=" * 60)

# 1. فحص جداول قاعدة البيانات
tables_to_check = [
    "tenants",
    "users",
    "profiles", 
    "subscriptions",
    "payments",
    "invoices",
    "transactions",
    "api_keys",
    "secrets",
    "configurations",
    "logs",
    "audit_logs"
]

for table in tables_to_check:
    cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/rest/v1/{table}?select=*&limit=5"] + auth_headers + ["-w", " HTTP %{http_code}"]
    run_curl(cmd, f"فحص جدول: {table}")

print("\n" + "=" * 60)
print("المرحلة 2: فحص وظائف Edge Functions")
print("=" * 60)

# 2. فحص Edge Functions
functions_to_check = [
    "tenant-payments",
    "generate-video",
    "generate-veo3", 
    "generate-sora2",
    "generate-kie-task",
    "user-profile",
    "billing",
    "admin"
]

for func in functions_to_check:
    # محاولة بدون معلمات
    cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/functions/v1/{func}"] + auth_headers + ["-w", " HTTP %{http_code}"]
    run_curl(cmd, f"فحص وظيفة: {func}")
    
    # محاولة مع معلمات شائعة
    for action in ["status", "info", "list", "get"]:
        cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/functions/v1/{func}?action={action}"] + auth_headers + ["-w", " HTTP %{http_code}"]
        run_curl(cmd, f"فحص وظيفة: {func}?action={action}")

print("\n" + "=" * 60)
print("المرحلة 3: فحص تخزين Supabase")
print("=" * 60)

# 3. فحص تخزين Supabase
storage_cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/storage/v1/bucket"] + auth_headers + ["-w", " HTTP %{http_code}"]
run_curl(storage_cmd, "فحص دلو التخزين")

# محاولة الدلاء الشائعة
buckets = ["uploads", "images", "videos", "documents", "exports", "backups"]
for bucket in buckets:
    cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/storage/v1/bucket/{bucket}/object"] + auth_headers + ["-w", " HTTP %{http_code}"]
    run_curl(cmd, f"فحص دلو: {bucket}")

print("\n" + "=" * 60)
print("المرحلة 4: فحص معلومات النظام")
print("=" * 60)

# 4. فحص معلومات النظام
system_endpoints = [
    "/rest/v1/",
    "/auth/v1/",
    "/storage/v1/",
    "/functions/v1/"
]

for endpoint in system_endpoints:
    cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}{endpoint}"] + auth_headers + ["-w", " HTTP %{http_code}"]
    run_curl(cmd, f"فحص نقطة النهاية: {endpoint}")

print("\n" + "=" * 60)
print("المرحلة 5: فحص التكوين والتعرض")
print("=" * 60)

# 5. فحص الملفات والتعرض
exposed_files = [
    "/.env",
    "/config.json",
    "/package.json",
    "/README.md",
    "/CHANGELOG.md",
    "/robots.txt",
    "/sitemap.xml",
    "/.git/HEAD",
    "/.env.example",
    "/docker-compose.yml",
    "/nginx.conf",
    "/webpack.config.js"
]

for file in exposed_files:
    cmd = ["curl", "-s", "-X", "GET", f"https://genmotions.com{file}", "-w", " HTTP %{http_code}"]
    run_curl(cmd, f"فحص ملف: {file}")

print("\n" + "=" * 60)
print("المرحلة 6: فحص رؤوس الأمان")
print("=" * 60)

# 6. فحص رؤوس الأمان
security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
    "X-XSS-Protection"
]

cmd = ["curl", "-s", "-I", "https://genmotions.com", "-w", " HTTP %{http_code}"]
print("\n🔍 فحص رؤوس الأمان للموقع الرئيسي")
try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    print(f"📊 الحالة: {result.stdout.split('HTTP/')[1].split()[0] if 'HTTP/' in result.stdout else 'Unknown'}")
    
    missing_headers = []
    for header in security_headers:
        if header not in result.stdout:
            missing_headers.append(header)
    
    if missing_headers:
        print("⚠️  رؤوس أمان مفقودة:")
        for header in missing_headers:
            print(f"   • {header}")
    else:
        print("✅ جميع رؤوس الأمان الرئيسية موجودة")
        
except Exception as e:
    print(f"💥 خطأ: {e}")

print("\n" + "=" * 60)
print("المرحلة 7: فحص معلومات الحساب الحالي")
print("=" * 60)

# 7. فحص معلومات الحساب الحالي
user_id = "051528e2-29f4-4c71-aac6-efd43e0bc7e1"

# معلومات المستخدم من Supabase Auth
cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/auth/v1/user"] + auth_headers + ["-w", " HTTP %{http_code}"]
user_info = run_curl(cmd, "معلومات المستخدم الحالي")

# البحث عن جميع البيانات المرتبطة بالمستخدم
print("\n🔍 البحث عن جميع البيانات المرتبطة بالمستخدم")
associations = [
    ("tenants", "owner_id"),
    ("user_tenants", "user_id"),
    ("subscriptions", "user_id"),
    ("user_subscriptions", "user_id"),
    ("payments", "user_id"),
    ("invoices", "user_id"),
    ("api_keys", "user_id"),
    ("user_tokens", "user_id"),
    ("sessions", "user_id"),
    ("activity_logs", "user_id")
]

for table, column in associations:
    cmd = ["curl", "-s", "-X", "GET", f"{supabase_url}/rest/v1/{table}?{column}=eq.{user_id}&select=*"] + auth_headers + ["-w", " HTTP %{http_code}"]
    run_curl(cmd, f"بيانات المستخدم في {table}")

print("\n" + "=" * 60)
print("📊 تقرير الفحص الأمني - النتائج")
print("=" * 60)

print("""
✅ **ما تم فحصه:**
1. جداول قاعدة البيانات
2. وظائف Edge Functions
3. تخزين الملفات
4. معلومات النظام
5. الملفات المعرضة
6. رؤوس الأمان
7. معلومات الحساب الحالي

🔍 **الخطوات التالية المقترحة:**
1. مراجعة البيانات الحساسة التي تم العثور عليها
2. اختبار صلاحيات الوصول (Horizontal/Vertical Privilege Escalation)
3. اختبار ثغرات الحقن (SQL Injection, NoSQL Injection)
4. اختبار صلاحيات الملفات والتخزين
5. اختبار صلاحيات الإدارة

⚠️ **ملاحظة أمنية:**
- أي معلومات حساسة تم العثور عليها يجب الإبلاغ عنها فورًا
- تأكد من أنك تملك الإذن لفحص هذا الموقع
- اتبع مبادئ الإفصاح المسؤول
""")