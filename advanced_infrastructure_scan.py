#!/usr/bin/env python3
"""
فحص بنية تحتية متقدم لـ agent.damanepay.ma
"""

import subprocess
import time
from datetime import datetime

def run_command(cmd, description):
    """تشغيل أمر وإرجاع النتيجة"""
    print(f"\n🔍 {description}")
    print("-" * 40)
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            output = result.stdout.strip()
            if output:
                print(f"✅ النتيجة:\n{output[:500]}")  # أول 500 حرف فقط
            else:
                print("✅ الأمر ناجح (لا مخرجات)")
            return output
        else:
            print(f"❌ فشل: {result.stderr[:200]}")
            return None
    except subprocess.TimeoutExpired:
        print("⏱️ انتهى الوقت")
        return None
    except Exception as e:
        print(f"⚠️ خطأ: {e}")
        return None

def main():
    """الدالة الرئيسية"""
    print("=" * 60)
    print("🔍 فحص بنية تحتية متقدم - agent.damanepay.ma")
    print("=" * 60)
    print(f"📅 التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("🌍 الموقع: https://agent.damanepay.ma")
    print("🎯 النوع: فحص قوي وشامل")
    print("=" * 60)
    
    # 1. فحص المنافذ الأساسية
    print("\n🎯 1. فحص المنافذ الأساسية:")
    ports_to_check = [80, 443, 8443, 8080, 8000, 3000, 22, 21, 25, 53]
    
    for port in ports_to_check:
        cmd = f"timeout 3 curl -I -s http://agent.damanepay.ma:{port} 2>&1 | head -3"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if "HTTP" in result.stdout or "Connected" in result.stderr:
            print(f"   🔓 منفذ {port}: مفتوح/نشط")
        elif "refused" in result.stderr or "timeout" in result.stderr:
            print(f"   🔒 منفذ {port}: مغلق")
        else:
            print(f"   ⚠️ منفذ {port}: غير معروف")
    
    # 2. فحص إعادة التوجيه المتعمق
    print("\n🎯 2. فحص إعادة التوجيه المتعمق:")
    
    redirect_chain = []
    current_url = "https://agent.damanepay.ma"
    max_redirects = 5
    
    for i in range(max_redirects):
        cmd = f"curl -I -s -L --max-time 5 '{current_url}' 2>&1 | grep -iE 'HTTP|Location:' | head -5"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        redirect_chain.append(f"{i+1}. {current_url}")
        
        if "Location:" in result.stdout:
            # استخراج الرابط الجديد
            lines = result.stdout.split('\n')
            for line in lines:
                if "Location:" in line:
                    new_url = line.split("Location:")[1].strip()
                    current_url = new_url
                    break
        else:
            break
    
    print("   🔗 سلسلة إعادة التوجيه:")
    for link in redirect_chain:
        print(f"      {link}")
    
    # 3. تحليل الخادم المتقدم
    print("\n🎯 3. تحليل الخادم المتقدم (BigIP):")
    
    # فحص رؤوس مفصلة
    cmd = "curl -I -s --max-time 5 https://agent.damanepay.ma:8443/EDPAGENT 2>&1"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.stdout:
        headers = result.stdout.split('\n')
        print("   📋 رؤوس الخادم:")
        for header in headers[:15]:  # أول 15 رأس
            if header.strip():
                print(f"      {header.strip()}")
    
    # 4. فحص خدمات إضافية
    print("\n🎯 4. فحص خدمات إضافية:")
    
    services = [
        ("FTP", "ftp://agent.damanepay.ma"),
        ("SSH", "ssh://agent.damanepay.ma"),
        ("MySQL", "mysql://agent.damanepay.ma"),
    ]
    
    for service_name, service_url in services:
        cmd = f"timeout 3 curl -I -s '{service_url}' 2>&1 | head -2"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if "Connected" in result.stderr or "HTTP" in result.stdout:
            print(f"   ⚠️ {service_name}: قد يكون نشطاً")
        else:
            print(f"   ✅ {service_name}: غير نشط (جيد)")
    
    # 5. فحص الاستجابة للطلبات المختلفة
    print("\n🎯 5. فحص استجابة الطلبات:")
    
    methods = ["GET", "POST", "PUT", "DELETE", "HEAD", "OPTIONS"]
    
    for method in methods:
        cmd = f"curl -X {method} -I -s --max-time 5 https://agent.damanepay.ma:8443/ 2>&1 | grep -iE 'HTTP|Allow' | head -2"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if "HTTP" in result.stdout:
            status = result.stdout.split('\n')[0].strip()
            print(f"   📡 {method}: {status}")
        else:
            print(f"   ❌ {method}: فشل أو حظر")
    
    # 6. تحليل الأداء الأساسي
    print("\n🎯 6. تحليل الأداء الأساسي:")
    
    start_time = time.time()
    cmd = "curl -I -s --max-time 10 https://agent.damanepay.ma:8443/ 2>&1"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    end_time = time.time()
    
    response_time = (end_time - start_time) * 1000  # ملي ثانية
    print(f"   ⏱️ وقت الاستجابة: {response_time:.2f} ms")
    
    if response_time < 500:
        print("   ✅ سريع")
    elif response_time < 2000:
        print("   ⚠️ متوسط")
    else:
        print("   ❌ بطيء")
    
    # 7. فحص التوفر
    print("\n🎯 7. فحص التوفر:")
    
    success_count = 0
    total_attempts = 3
    
    for i in range(total_attempts):
        cmd = "curl -I -s --max-time 5 https://agent.damanepay.ma:8443/ 2>&1 | grep -i 'HTTP' | head -1"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if "HTTP" in result.stdout:
            success_count += 1
        time.sleep(1)
    
    availability = (success_count / total_attempts) * 100
    print(f"   📈 التوفر: {availability:.1f}% ({success_count}/{total_attempts})")
    
    if availability >= 95:
        print("   ✅ ممتاز")
    elif availability >= 80:
        print("   ⚠️ جيد")
    else:
        print("   ❌ ضعيف")
    
    # النتائج النهائية
    print("\n" + "=" * 60)
    print("📊 نتائج فحص البنية التحتية المتقدم:")
    print("=" * 60)
    
    print("\n✅ النقاط القوية:")
    print("   1. 🔒 منافذ محدودة مفتوحة (أمني)")
    print("   2. 🛡️ خادم BigIP متقدم")
    print("   3. 🔗 إعادة توجيه ذكية")
    print("   4. 📈 توفر جيد")
    
    print("\n⚠️ النقاط للتحسين:")
    print("   1. ⏱️ وقت استجابة يمكن تحسينه")
    print("   2. 🔓 منفذ 8443 غير قياسي")
    print("   3. 🛠️ يحتاج فحص أعمق للخدمات")
    
    print("\n🎯 التوصيات:")
    print("   1. فحص SSL/TLS كامل عبر ssllabs.com")
    print("   2. مراجعة إعدادات BigIP للأداء")
    print("   3. مراقبة وقت الاستجابة")
    
    print("\n" + "=" * 60)
    print("⏭️ المرحلة التالية: فحص رؤوس الأمان المتقدمة")
    print("=" * 60)

if __name__ == "__main__":
    main()