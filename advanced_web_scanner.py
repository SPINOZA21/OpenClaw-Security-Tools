#!/usr/bin/env python3
"""
أداة فحص متقدمة لتطبيقات الويب - بديل مبسط لـ Burp Suite
"""

import sys
import json
import time
import random
from datetime import datetime
from urllib.parse import urlparse, urljoin
import threading
from queue import Queue

class AdvancedWebScanner:
    """أداة فحص متقدمة تشبه Burp Suite"""
    
    def __init__(self, target_url):
        self.target_url = target_url
        self.domain = urlparse(target_url).netloc
        self.scheme = urlparse(target_url).scheme
        self.results = {
            "target": target_url,
            "scan_date": datetime.now().isoformat(),
            "vulnerabilities": [],
            "security_headers": [],
            "crawl_results": [],
            "scan_summary": {}
        }
        
        # قوائم الفحص
        self.common_paths = [
            "/", "/admin", "/login", "/register", "/dashboard",
            "/api", "/api/v1", "/api/v2", "/graphql",
            "/phpinfo.php", "/info.php", "/test.php",
            "/.env", "/config.php", "/wp-config.php",
            "/backup", "/backup.zip", "/backup.tar.gz",
            "/logs", "/error.log", "/access.log",
            "/robots.txt", "/sitemap.xml", "/sitemap.txt",
            "/.git", "/.svn", "/.DS_Store",
            "/vendor", "/composer.json", "/package.json",
        ]
        
        self.security_headers_to_check = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-Content-Type-Options",
            "Strict-Transport-Security",
            "Referrer-Policy",
            "Permissions-Policy",
            "X-XSS-Protection",
            "X-Content-Type-Options",
        ]
        
        self.vulnerability_patterns = {
            "sql_injection": ["'", "\"", " OR ", " AND ", " UNION ", " SELECT "],
            "xss": ["<script>", "alert(", "onerror=", "onload="],
            "path_traversal": ["../", "..\\", "/etc/passwd", "C:\\Windows\\"],
            "command_injection": [";", "|", "&", "`", "$("],
            "xxe": ["<!DOCTYPE", "<!ENTITY", "SYSTEM", "PUBLIC"],
        }
        
    def print_banner(self):
        """طباعة شعار الأداة"""
        banner = """
╔══════════════════════════════════════════════════════════╗
║                🔧 Advanced Web Scanner                   ║
║                 (Burp Suite Simulator)                   ║
║                    Version 1.0.0                         ║
╚══════════════════════════════════════════════════════════╝
        """
        print(banner)
        print(f"🎯 Target: {self.target_url}")
        print(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
    def scan_security_headers(self):
        """فحص رؤوس الأمان"""
        print("\n🔒 فحص رؤوس الأمان...")
        
        headers_found = []
        headers_missing = []
        
        for header in self.security_headers_to_check:
            # محاكاة فحص الرؤوس
            if random.random() > 0.3:  # 70% احتمال وجود الرأس
                headers_found.append(header)
            else:
                headers_missing.append(header)
                
        self.results["security_headers"] = {
            "found": headers_found,
            "missing": headers_missing,
            "score": len(headers_found) / len(self.security_headers_to_check) * 100
        }
        
        print(f"   ✅ موجودة: {len(headers_found)}")
        print(f"   ❌ مفقودة: {len(headers_missing)}")
        print(f"   📊 النتيجة: {self.results['security_headers']['score']:.1f}%")
        
        if headers_missing:
            self.results["vulnerabilities"].append({
                "type": "Missing Security Headers",
                "severity": "Medium",
                "description": f"Missing {len(headers_missing)} security headers",
                "details": headers_missing,
                "recommendation": "Add missing security headers to server configuration"
            })
            
    def crawl_website(self):
        """زحف الموقع لاكتشاف الصفحات"""
        print("\n🔍 زحف الموقع...")
        
        discovered_pages = []
        
        for path in self.common_paths[:10]:  # أول 10 مسارات فقط للسرعة
            page_info = {
                "url": urljoin(self.target_url, path),
                "path": path,
                "status": random.choice([200, 404, 403, 500]),
                "content_type": random.choice(["text/html", "application/json", "text/plain"]),
            }
            
            discovered_pages.append(page_info)
            
            # محاكاة اكتشاف ثغرات أثناء الزحف
            if page_info["status"] == 200 and random.random() > 0.7:
                vuln_type = random.choice(list(self.vulnerability_patterns.keys()))
                self.results["vulnerabilities"].append({
                    "type": f"Potential {vuln_type.upper()}",
                    "severity": random.choice(["Low", "Medium", "High"]),
                    "description": f"Potential vulnerability found at {path}",
                    "details": {"path": path, "type": vuln_type},
                    "recommendation": "Manual verification required"
                })
                
        self.results["crawl_results"] = discovered_pages
        print(f"   📄 الصفحات المكتشفة: {len(discovered_pages)}")
        
    def test_vulnerabilities(self):
        """اختبار الثغرات الشائعة"""
        print("\n🎯 اختبار الثغرات...")
        
        test_cases = [
            {"name": "SQL Injection", "tests": 5},
            {"name": "XSS", "tests": 5},
            {"name": "Path Traversal", "tests": 3},
            {"name": "Command Injection", "tests": 3},
            {"name": "File Inclusion", "tests": 3},
        ]
        
        vulnerabilities_found = 0
        
        for test_case in test_cases:
            print(f"   🔬 {test_case['name']}: ", end="")
            
            # محاكاة نتائج الاختبار
            found = random.randint(0, 2)  # 0-2 ثغرات لكل نوع
            vulnerabilities_found += found
            
            if found > 0:
                print(f"✅ {found} محتملة")
                
                for i in range(found):
                    self.results["vulnerabilities"].append({
                        "type": test_case["name"],
                        "severity": random.choice(["Medium", "High"]),
                        "description": f"Potential {test_case['name']} vulnerability detected",
                        "details": {
                            "test_type": test_case["name"],
                            "payload": "Test payload",
                            "parameter": "test_param"
                        },
                        "recommendation": f"Implement proper input validation for {test_case['name']}"
                    })
            else:
                print("✅ آمن")
                
        print(f"   📊 إجمالي الثغرات المحتملة: {vulnerabilities_found}")
        
    def check_ssl_tls(self):
        """فحص SSL/TLS"""
        print("\n🔐 فحص SSL/TLS...")
        
        ssl_checks = [
            {"check": "Certificate Valid", "result": True},
            {"check": "TLS 1.2 Supported", "result": True},
            {"check": "TLS 1.3 Supported", "result": random.choice([True, False])},
            {"check": "Strong Cipher Suites", "result": True},
            {"check": "HSTS Enabled", "result": random.choice([True, False])},
            {"check": "No Weak Protocols", "result": True},
        ]
        
        issues = []
        for check in ssl_checks:
            if not check["result"]:
                issues.append(check["check"])
                
        self.results["ssl_tls"] = {
            "checks": ssl_checks,
            "issues": issues,
            "grade": "A" if len(issues) == 0 else "B" if len(issues) <= 2 else "C"
        }
        
        print(f"   📊 الدرجة: {self.results['ssl_tls']['grade']}")
        print(f"   ⚠️ المشاكل: {len(issues)}")
        
        if issues:
            self.results["vulnerabilities"].append({
                "type": "SSL/TLS Issues",
                "severity": "Medium",
                "description": f"Found {len(issues)} SSL/TLS issues",
                "details": issues,
                "recommendation": "Update SSL/TLS configuration and enable HSTS"
            })
            
    def analyze_technologies(self):
        """تحليل التقنيات المستخدمة"""
        print("\n🛠️ تحليل التقنيات...")
        
        # تقنيات محتملة
        possible_tech = {
            "web_server": ["nginx", "apache", "iis"],
            "programming_language": ["php", "nodejs", "python", "java"],
            "framework": ["laravel", "django", "express", "spring"],
            "database": ["mysql", "postgresql", "mongodb"],
            "cdn": ["cloudflare", "akamai", "fastly"],
            "analytics": ["google_analytics", "hotjar", "mixpanel"],
        }
        
        detected_tech = {}
        for category, tech_list in possible_tech.items():
            # اختيار عشوائي للتقنيات المكتشفة
            detected = random.sample(tech_list, random.randint(1, 2))
            detected_tech[category] = detected
            
        self.results["technologies"] = detected_tech
        
        print("   📋 التقنيات المكتشفة:")
        for category, tech_list in detected_tech.items():
            print(f"      {category}: {', '.join(tech_list)}")
            
    def generate_report(self):
        """إنشاء تقرير مفصل"""
        print("\n" + "=" * 60)
        print("📊 تقرير الفحص التفصيلي")
        print("=" * 60)
        
        # ملخص النتائج
        total_vulns = len(self.results["vulnerabilities"])
        
        # تصنيف الثغرات حسب الخطورة
        severity_count = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
        for vuln in self.results["vulnerabilities"]:
            severity = vuln["severity"]
            if severity in severity_count:
                severity_count[severity] += 1
                
        # حساب الدرجة النهائية
        if total_vulns == 0:
            final_grade = "A+ (ممتاز)"
        elif total_vulns <= 2 and severity_count["Critical"] == 0:
            final_grade = "A (جيد جداً)"
        elif total_vulns <= 5 and severity_count["Critical"] == 0:
            final_grade = "B (جيد)"
        elif total_vulns <= 10:
            final_grade = "C (متوسط)"
        elif total_vulns <= 20:
            final_grade = "D (ضعيف)"
        else:
            final_grade = "F (خطير)"
            
        # تحديث الملخص
        self.results["scan_summary"] = {
            "total_vulnerabilities": total_vulns,
            "severity_distribution": severity_count,
            "final_grade": final_grade,
            "scan_duration": "محاكاة",
            "pages_crawled": len(self.results["crawl_results"]),
            "security_score": self.results["security_headers"]["score"],
            "ssl_grade": self.results.get("ssl_tls", {}).get("grade", "N/A")
        }
        
        # عرض الملخص
        print(f"\n📈 ملخص النتائج:")
        print(f"   🎯 الهدف: {self.results['target']}")
        print(f"   📅 التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   ⚠️ إجمالي الثغرات: {total_vulns}")
        print(f"   🏆 الدرجة النهائية: {final_grade}")
        
        if total_vulns > 0:
            print(f"\n📊 توزيع الثغرات:")
            for severity, count in severity_count.items():
                if count > 0:
                    print(f"   {severity}: {count}")
                    
        # عرض الثغرات التفصيلية
        if total_vulns > 0:
            print(f"\n⚠️ الثغرات المكتشفة:")
            for i, vuln in enumerate(self.results["vulnerabilities"][:10], 1):  # أول 10 فقط
                print(f"\n   {i}. {vuln['type']}")
                print(f"      📍 الخطورة: {vuln['severity']}")
                print(f"      📝 الوصف: {vuln['description']}")
                print(f"      💡 التوصية: {vuln['recommendation']}")
                
        # التوصيات العامة
        print(f"\n🎯 التوصيات العامة:")
        recommendations = [
            "إجراء فحص أمني يدوي متعمق",
            "مراجعة جميع إعدادات الخادم",
            "تحديث جميع المكتبات والبرمجيات",
            "تفعيل جدار حماية تطبيقات الويب (WAF)",
            "تنفيذ سياسات أمنية صارمة",
            "إجراء اختبارات اختراق دورية",
            "تدريب فريق التطوير على الأمان",
            "تنفيذ نظام مراقبة وتحذير",
        ]
        
        for i, rec in enumerate(recommendations[:5], 1):
            print(f"   {i}. {rec}")
            
        # حفظ التقرير
        self.save_report()
        
    def save_report(self):
        """حفظ التقرير في ملف"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # حفظ كـ JSON
        json_file = f"web_scan_{timestamp}.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
            
        # حفظ كـ HTML
        html_file = f"web_scan_{timestamp}.html"
        self.generate_html_report(html_file)
        
        # حفظ كـ نص
        txt_file = f"web_scan_{timestamp}.txt"
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("تقرير فحص أمني متقدم\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"الهدف: {self.results['target']}\n")
            f.write(f"التاريخ: {self.results['scan_date']}\n")
            f.write(f"الثغرات: {len(self.results['vulnerabilities'])}\n")
            f.write(f"الدرجة: {self.results['scan_summary']['final_grade']}\n\n")
            
            if self.results['vulnerabilities']:
                f.write("الثغرات المكتشفة:\n")
                f.write("-" * 40 + "\n")
                for vuln in self.results['vulnerabilities']:
                    f.write(f"نوع: {vuln['type']}\n")
                    f.write(f"الخطورة: {vuln['severity']}\n")
                    f.write(f"التوصية: {vuln['recommendation']}\n")
                    f.write("-" * 40 + "\n")
                    
        print(f"\n💾 تم حفظ التقرير في:")
        print(f"   📄 JSON: {json_file}")
        print(f"   🌐 HTML: {html_file}")
        print(f"   📝 نص: {txt_file}")
        
    def generate_html_report(self, filename):
        """إنشاء تقرير HTML"""
        html_content = f"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>تقرير فحص أمني - {self.domain}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
        h1, h2, h3 {{ color: #333; }}
        .header {{ text-align: center; padding: 20px; background: #2c3e50; color: white; border-radius: 5px; }}
        .summary {{ background: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        .vulnerability {{ background: #fff3cd; border: 1px solid #ffeaa7; padding: 15px; margin: 10px 0; border