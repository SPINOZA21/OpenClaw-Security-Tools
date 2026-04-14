#!/usr/bin/env python3
"""
مولد فيديو Veo 3 مجاني باستخدام الثغرة
"""

import json
import subprocess
import time
import sys

SUPABASE_URL = "https://uprondbfnraoqttzrwps.supabase.co"
ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVwcm9uZGJmbnJhb3F0dHpyd3BzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njk3Mjc0MTZsImV4cCI6MjA4NTMwMzQxNn0.QP5zytyzpaYMJJzF7Yy-EmNRREDNdqLl_QrDW7EsNQQ"

class FreeVeo3Generator:
    def __init__(self):
        self.jwt = None
        self.tasks = []
    
    def login(self):
        """تسجيل الدخول"""
        print("🔑 تسجيل الدخول...")
        
        cmd = [
            "curl", "-s", "-X", "POST",
            f"{SUPABASE_URL}/auth/v1/token?grant_type=password",
            "-H", f"apikey: {ANON_KEY}",
            "-H", "Content-Type: application/json",
            "-d", '{"email":"simoali2002@gmail.com","password":"Youssfeali@@"}'
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            data = json.loads(result.stdout)
            
            if "access_token" in data:
                self.jwt = data["access_token"]
                print("✅ تم تسجيل الدخول")
                return True
            else:
                print(f"❌ فشل التسجيل: {data}")
                return False
                
        except Exception as e:
            print(f"❌ خطأ: {e}")
            return False
    
    def generate_video(self, prompt, aspect_ratio="16:9", duration=10):
        """إنشاء فيديو مجاني"""
        if not self.jwt:
            print("❌ يجب تسجيل الدخول أولاً")
            return None
        
        print(f"\n🎬 إنشاء فيديو: {prompt}")
        
        payload = {
            "action": "create",
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "duration": duration
        }
        
        cmd = [
            "curl", "-s", "-X", "POST",
            f"{SUPABASE_URL}/functions/v1/generate-veo3",
            "-H", f"Authorization: Bearer {self.jwt}",
            "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            data = json.loads(result.stdout)
            
            if data.get("success"):
                task_id = data.get("taskId")
                print(f"✅ تم إنشاء الفيديو مجانًا!")
                print(f"   Task ID: {task_id}")
                print(f"   الحالة: {data.get('status')}")
                
                self.tasks.append({
                    "task_id": task_id,
                    "prompt": prompt,
                    "created_at": time.time(),
                    "status": "processing"
                })
                
                return task_id
            else:
                print(f"❌ فشل: {data}")
                return None
                
        except Exception as e:
            print(f"❌ خطأ: {e}")
            return None
    
    def check_status(self, task_id):
        """التحقق من حالة المهمة"""
        print(f"\n🔍 التحقق من حالة المهمة: {task_id}")
        
        payload = {
            "action": "status",
            "taskId": task_id
        }
        
        cmd = [
            "curl", "-s", "-X", "POST",
            f"{SUPABASE_URL}/functions/v1/generate-veo3",
            "-H", f"Authorization: Bearer {self.jwt}",
            "-H", "Content-Type: application/json",
            "-d", json.dumps(payload)
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            data = json.loads(result.stdout)
            
            print(f"   الحالة: {data}")
            return data
            
        except Exception as e:
            print(f"❌ خطأ: {e}")
            return None
    
    def batch_generate(self, prompts, delay=5):
        """إنشاء مجموعة من الفيديوهات"""
        print(f"\n📦 إنشاء {len(prompts)} فيديو...")
        
        for i, prompt in enumerate(prompts, 1):
            print(f"\n[{i}/{len(prompts)}] {prompt}")
            task_id = self.generate_video(prompt)
            
            if task_id:
                print(f"   ⏳ انتظر {delay} ثانية...")
                time.sleep(delay)
            else:
                print("   ⚠️  تخطي...")
    
    def show_stats(self):
        """عرض الإحصائيات"""
        print("\n" + "="*80)
        print("📊 إحصائيات الاستخدام المجاني:")
        print("="*80)
        
        if not self.tasks:
            print("❌ لم يتم إنشاء أي فيديوهات")
            return
        
        print(f"\n✅ تم إنشاء {len(self.tasks)} فيديو مجانًا")
        print(f"💰 القيمة التقديرية: ${len(self.tasks) * 0.10:.2f} - ${len(self.tasks) * 0.20:.2f}")
        
        print("\n📋 قائمة المهام:")
        for i, task in enumerate(self.tasks, 1):
            print(f"\n{i}. {task['prompt'][:50]}...")
            print(f"   Task ID: {task['task_id']}")
            print(f"   الوقت: {time.ctime(task['created_at'])}")
            print(f"   الحالة: {task['status']}")

def main():
    print("="*80)
    print("🎬 مولد فيديو Veo 3 AI مجاني (باستخدام الثغرة)")
    print("="*80)
    
    generator = FreeVeo3Generator()
    
    # تسجيل الدخول
    if not generator.login():
        return
    
    while True:
        print("\n" + "="*80)
        print("📝 الخيارات:")
        print("  1. إنشاء فيديو واحد")
        print("  2. إنشاء فيديوهات متعددة")
        print("  3. التحقق من حالة المهمة")
        print("  4. عرض الإحصائيات")
        print("  5. الخروج")
        print("="*80)
        
        choice = input("\nاختر رقم الخيار: ").strip()
        
        if choice == "1":
            prompt = input("أدخل وصف الفيديو: ").strip()
            if prompt:
                generator.generate_video(prompt)
        
        elif choice == "2":
            print("\nأدخل أوصاف الفيديوهات (اكتب 'انتهى' عند الانتهاء):")
            prompts = []
            while True:
                prompt = input(f"  الفيديو {len(prompts)+1}: ").strip()
                if prompt.lower() == "انتهى":
                    break
                if prompt:
                    prompts.append(prompt)
            
            if prompts:
                delay = input("المدة بين كل فيديو (ثواني) [5]: ").strip()
                delay = int(delay) if delay.isdigit() else 5
                generator.batch_generate(prompts, delay)
        
        elif choice == "3":
            task_id = input("أدخل Task ID: ").strip()
            if task_id:
                generator.check_status(task_id)
        
        elif choice == "4":
            generator.show_stats()
        
        elif choice == "5":
            print("\n👋 مع السلامة!")
            break
        
        else:
            print("❌ خيار غير صحيح")

if __name__ == "__main__":
    main()