# Week 6: Computer Troubleshooting: Common Issues and Solutions
# الأسبوع السادس: استكشاف أخطاء الحاسوب وإصلاحها: المشاكل الشائعة والحلول

---

## 📚 Learning Objectives | أهداف التعلم

By the end of this lecture, students will be able to:
- Identify common computer problems and their symptoms
- Apply systematic troubleshooting methodology
- Solve hardware and software issues
- Use diagnostic tools effectively

---

## 1. Troubleshooting Methodology | منهجية استكشاف الأخطاء

### 1.1 The 6-Step Troubleshooting Process | عملية استكشاف الأخطاء من 6 خطوات

```
┌─────────────────────────────────────────────────────────┐
│            TROUBLESHOOTING METHODOLOGY                   │
│            منهجية استكشاف الأخطاء                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1️⃣ IDENTIFY THE PROBLEM                               │
│      تحديد المشكلة                                      │
│      • Ask questions                                    │
│      • Verify the issue                                 │
│      • Document symptoms                                │
│            │                                             │
│            ▼                                             │
│   2️⃣ ESTABLISH A THEORY                                 │
│      وضع نظرية                                          │
│      • Consider obvious causes first                    │
│      • Research similar issues                          │
│            │                                             │
│            ▼                                             │
│   3️⃣ TEST THE THEORY                                    │
│      اختبار النظرية                                     │
│      • If confirmed, plan solution                      │
│      • If not, establish new theory                     │
│            │                                             │
│            ▼                                             │
│   4️⃣ ESTABLISH A PLAN OF ACTION                         │
│      وضع خطة العمل                                      │
│      • Plan the fix                                     │
│      • Consider side effects                            │
│            │                                             │
│            ▼                                             │
│   5️⃣ IMPLEMENT THE SOLUTION                             │
│      تنفيذ الحل                                         │
│      • Apply the fix                                    │
│      • Test functionality                               │
│            │                                             │
│            ▼                                             │
│   6️⃣ VERIFY & DOCUMENT                                  │
│      التحقق والتوثيق                                    │
│      • Confirm problem is solved                        │
│      • Document the solution                            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 2. Hardware Troubleshooting | استكشاف أخطاء العتاد

### 2.1 Computer Won't Turn On | الحاسوب لا يعمل

```
┌─────────────────────────────────────────────────────────┐
│         COMPUTER WON'T POWER ON - FLOWCHART             │
│          الحاسوب لا يعمل - مخطط انسيابي                │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   START: Computer won't turn on                         │
│          الحاسوب لا يبدأ                                │
│            │                                             │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ Check power     │   NO    ┌───────────────────┐    │
│   │ outlet working? │───────►│ Try different outlet│    │
│   └────────┬────────┘        │ جرب مقبس آخر       │    │
│            │ YES              └───────────────────┘    │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ Power cable     │   NO    ┌───────────────────┐    │
│   │ connected?      │───────►│ Connect/Replace    │    │
│   └────────┬────────┘        │ cable              │    │
│            │ YES              └───────────────────┘    │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ PSU switch ON?  │   NO    ┌───────────────────┐    │
│   │ (I = ON)        │───────►│ Turn switch to ON  │    │
│   └────────┬────────┘        └───────────────────┘    │
│            │ YES                                        │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ LED lights or   │   NO    ┌───────────────────┐    │
│   │ fans spinning?  │───────►│ Check/Replace PSU  │    │
│   └────────┬────────┘        │ فحص/تبديل PSU     │    │
│            │ YES                                        │
│            ▼                                             │
│   Continue to POST diagnostics                          │
│   متابعة فحص POST                                       │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Power Issues Summary | ملخص مشاكل الطاقة

| Symptom | العرض | Possible Cause | Solution |
|---------|-------|----------------|----------|
| No power at all | لا طاقة نهائياً | Dead outlet/cable | Check outlet/cable |
| Fans spin briefly | المراوح تدور لحظة | PSU failing | Replace PSU |
| Clicking sound | صوت طقطقة | Hard drive failure | Replace HDD |
| Burning smell | رائحة احتراق | Component failure | Power off immediately |

---

### 2.2 POST and Beep Codes | أصوات POST التشخيصية

```
┌─────────────────────────────────────────────────────────┐
│                 POST BEEP CODES                          │
│                أصوات POST التشخيصية                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   BEEP PATTERN        MEANING            الدلالة        │
│   ─────────────────────────────────────────────────────  │
│                                                          │
│   1 short beep        System OK          النظام جيد     │
│   طنة قصيرة واحدة                                        │
│                                                          │
│   2 short beeps       CMOS error         خطأ CMOS       │
│   طنتان قصيرتان                                         │
│                                                          │
│   3 long beeps        Memory (RAM)       خطأ الذاكرة    │
│   3 طنات طويلة        error                             │
│                                                          │
│   Continuous beep     RAM not detected   RAM غير موجودة │
│   طنة متواصلة                                           │
│                                                          │
│   1 long + 2 short    Video/GPU error    خطأ الفيديو    │
│   1 طويلة + 2 قصيرة                                     │
│                                                          │
│   1 long + 3 short    Video memory       خطأ ذاكرة      │
│   1 طويلة + 3 قصيرة   error              الفيديو        │
│                                                          │
│   ⚠️ Note: Codes vary by BIOS manufacturer              │
│   ملاحظة: الرموز تختلف حسب الشركة المصنعة للـ BIOS     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.3 Overheating Issues | مشاكل ارتفاع الحرارة

```
┌─────────────────────────────────────────────────────────┐
│              OVERHEATING SYMPTOMS & SOLUTIONS            │
│              أعراض وحلول ارتفاع الحرارة                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   🌡️ SYMPTOMS | الأعراض:                                 │
│   • Random shutdowns                                    │
│   • Slow performance                                    │
│   • Blue screen errors                                  │
│   • Loud fan noise                                      │
│   • Hot to touch                                        │
│                                                          │
│   🔧 CAUSES & SOLUTIONS | الأسباب والحلول:              │
│                                                          │
│   CAUSE                    SOLUTION                     │
│   السبب                    الحل                         │
│   ───────────────────────────────────────────────────   │
│   Dust buildup             Clean with compressed air    │
│   تراكم الغبار            تنظيف بالهواء المضغوط        │
│                                                          │
│   Blocked vents            Clear obstructions           │
│   فتحات مسدودة            إزالة العوائق                │
│                                                          │
│   Dried thermal paste      Replace thermal paste        │
│   معجون حراري جاف         تغيير المعجون الحراري        │
│                                                          │
│   Failing fans             Replace fans                 │
│   مراوح تالفة             تبديل المراوح               │
│                                                          │
│   Poor ventilation         Improve airflow              │
│   تهوية سيئة              تحسين تدفق الهواء            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.4 Storage Device Issues | مشاكل أجهزة التخزين

```
┌─────────────────────────────────────────────────────────┐
│           STORAGE TROUBLESHOOTING                        │
│           استكشاف أخطاء التخزين                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   HDD ISSUES | مشاكل القرص الصلب:                        │
│   ┌─────────────────────────────────────────────────┐   │
│   │ Symptom          │ Cause          │ Solution    │   │
│   │ العرض            │ السبب          │ الحل        │   │
│   ├───────────────────────────────────────────────── │   │
│   │ Clicking sound   │ Head failure   │ Replace HDD │   │
│   │ صوت طقطقة        │ عطل الرأس      │ استبدال     │   │
│   │                  │                │              │   │
│   │ Slow access      │ Bad sectors    │ Run CHKDSK  │   │
│   │ وصول بطيء       │ قطاعات تالفة   │ تشغيل CHKDSK│   │
│   │                  │                │              │   │
│   │ Not detected     │ Cable/Power    │ Check cables│   │
│   │ غير متعرف عليه  │ الكابل/الطاقة  │ فحص الكابلات│   │
│   │                  │                │              │   │
│   │ Data corruption  │ Failing drive  │ Backup NOW  │   │
│   │ تلف البيانات    │ قرص يتلف      │ نسخ احتياطي │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   SSD ISSUES | مشاكل SSD:                                │
│   • Sudden failure (no warning)                         │
│   • Firmware issues - update firmware                   │
│   • TRIM not enabled - enable TRIM                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 3. Software Troubleshooting | استكشاف أخطاء البرمجيات

### 3.1 Windows Startup Issues | مشاكل بدء تشغيل Windows

```
┌─────────────────────────────────────────────────────────┐
│           WINDOWS STARTUP TROUBLESHOOTING                │
│          استكشاف أخطاء بدء تشغيل Windows               │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   SYMPTOM: Windows won't boot                           │
│   العرض: Windows لا يبدأ                                │
│                                                          │
│   ┌──────────────────────────────────────────────────┐  │
│   │              BOOT OPTIONS MENU                   │  │
│   │              قائمة خيارات الإقلاع                │  │
│   │                                                  │  │
│   │   Press F8 or Shift+F8 during startup           │  │
│   │                                                  │  │
│   │   1. 🔧 Safe Mode                               │  │
│   │      الوضع الآمن                                │  │
│   │                                                  │  │
│   │   2. 🔧 Safe Mode with Networking               │  │
│   │      الوضع الآمن مع الشبكة                      │  │
│   │                                                  │  │
│   │   3. 🔧 Safe Mode with Command Prompt           │  │
│   │      الوضع الآمن مع موجه الأوامر               │  │
│   │                                                  │  │
│   │   4. 🔄 Last Known Good Configuration           │  │
│   │      آخر تكوين صالح                             │  │
│   │                                                  │  │
│   │   5. 🛠️ Startup Repair                          │  │
│   │      إصلاح بدء التشغيل                          │  │
│   │                                                  │  │
│   │   6. 🔙 System Restore                          │  │
│   │      استعادة النظام                             │  │
│   │                                                  │  │
│   └──────────────────────────────────────────────────┘  │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Common Startup Errors | أخطاء بدء التشغيل الشائعة

| Error | الخطأ | Solution |
|-------|-------|----------|
| BOOTMGR is missing | BOOTMGR مفقود | Repair boot sector |
| Blue Screen of Death (BSOD) | شاشة الموت الزرقاء | Boot to Safe Mode |
| Startup loop | حلقة إعادة التشغيل | System Restore |
| Black screen | شاشة سوداء | Check display, Safe Mode |
| "No operating system found" | لم يتم العثور على نظام | Check boot order in BIOS |

---

### 3.2 Blue Screen of Death (BSOD) | شاشة الموت الزرقاء

```
┌─────────────────────────────────────────────────────────┐
│                    BSOD ANALYSIS                         │
│                 تحليل الشاشة الزرقاء                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌──────────────────────────────────────────────────┐  │
│   │    :(                                            │  │
│   │    Your PC ran into a problem and needs to      │  │
│   │    restart. We're just collecting some error    │  │
│   │    info, and then we'll restart for you.        │  │
│   │                                                  │  │
│   │    0% complete                                   │  │
│   │                                                  │  │
│   │    Stop code: DRIVER_IRQL_NOT_LESS_OR_EQUAL    │  │
│   │    ─────────────────────────────────────────    │  │
│   │              ▲ Error code for diagnosis         │  │
│   │              رمز الخطأ للتشخيص                 │  │
│   └──────────────────────────────────────────────────┘  │
│                                                          │
│   COMMON BSOD CODES | رموز BSOD الشائعة:                │
│                                                          │
│   CODE                    LIKELY CAUSE                  │
│   ─────────────────────────────────────────────────     │
│   IRQL_NOT_LESS_OR_EQUAL  Driver issue                  │
│                           مشكلة في تعريف               │
│                                                          │
│   PAGE_FAULT_IN_NONPAGED  RAM error                     │
│                           خطأ في الذاكرة               │
│                                                          │
│   MEMORY_MANAGEMENT       RAM/Driver issue              │
│                           ذاكرة/تعريف                  │
│                                                          │
│   CRITICAL_PROCESS_DIED   System file corruption        │
│                           تلف ملفات النظام            │
│                                                          │
│   SYSTEM_SERVICE_EXCEPTION Driver/Software issue        │
│                           تعريف/برنامج               │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 3.3 Slow Computer Performance | بطء أداء الحاسوب

```
┌─────────────────────────────────────────────────────────┐
│         SLOW COMPUTER - CAUSES & SOLUTIONS               │
│          بطء الحاسوب - الأسباب والحلول                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   🔍 DIAGNOSIS STEPS | خطوات التشخيص:                    │
│                                                          │
│   1. Open Task Manager (Ctrl+Shift+Esc)                 │
│      افتح مدير المهام                                   │
│                                                          │
│   2. Check Performance tab:                             │
│      تحقق من تبويب الأداء:                              │
│      ┌────────────────────────────────────────────┐     │
│      │ CPU:  [████████████████░░░░] 80%           │     │
│      │ Memory: [██████████████████░░] 90%         │     │
│      │ Disk: [████████████████████] 100%          │     │
│      └────────────────────────────────────────────┘     │
│                                                          │
│   ISSUE               SOLUTION                          │
│   المشكلة             الحل                              │
│   ─────────────────────────────────────────────────     │
│   High CPU usage      Find & close high-CPU process    │
│   استخدام CPU عالي   أغلق العملية المستهلكة           │
│                                                          │
│   High RAM usage      Close apps, add more RAM          │
│   استخدام RAM عالي   أغلق التطبيقات، أضف RAM          │
│                                                          │
│   High Disk usage     Check for malware, upgrade to SSD │
│   استخدام قرص عالي   افحص البرمجيات، رقي لـ SSD       │
│                                                          │
│   Too many startups   Disable startup programs          │
│   برامج بدء كثيرة    عطل برامج البدء                  │
│                                                          │
│   Fragmented HDD      Run defragmentation               │
│   قرص مجزأ           شغل إلغاء التجزئة               │
│                                                          │
│   Malware infection   Run antivirus scan                │
│   إصابة ببرمجيات     شغل فحص مضاد الفيروسات          │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 3.4 Application Crashes | تعطل التطبيقات

```
┌─────────────────────────────────────────────────────────┐
│           APPLICATION CRASH TROUBLESHOOTING              │
│           استكشاف أخطاء تعطل التطبيقات                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   COMMON CAUSES | الأسباب الشائعة:                       │
│                                                          │
│   1. 💾 Insufficient memory                             │
│      ذاكرة غير كافية                                    │
│                                                          │
│   2. 🔄 Outdated software                               │
│      برنامج قديم                                        │
│                                                          │
│   3. 🔌 Compatibility issues                            │
│      مشاكل التوافق                                      │
│                                                          │
│   4. 📁 Corrupted files                                 │
│      ملفات تالفة                                        │
│                                                          │
│   5. 🔧 Missing dependencies                            │
│      تبعيات مفقودة                                      │
│                                                          │
│   SOLUTIONS | الحلول:                                    │
│   ┌─────────────────────────────────────────────────┐   │
│   │ • Update the application                        │   │
│   │ • Reinstall the application                     │   │
│   │ • Run in compatibility mode                     │   │
│   │ • Run as administrator                          │   │
│   │ • Check Event Viewer for details                │   │
│   │ • Update Windows and drivers                    │   │
│   │ • Clear application cache                       │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 4. Network Troubleshooting | استكشاف أخطاء الشبكة

### 4.1 No Internet Connection | لا يوجد اتصال بالإنترنت

```
┌─────────────────────────────────────────────────────────┐
│         NETWORK TROUBLESHOOTING FLOWCHART                │
│          مخطط استكشاف أخطاء الشبكة                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   START: No Internet                                    │
│          لا يوجد إنترنت                                 │
│            │                                             │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ Check physical  │   NO    ┌───────────────────┐    │
│   │ connections?    │───────►│ Reconnect cables   │    │
│   └────────┬────────┘        │ أعد توصيل الكابلات │    │
│            │ YES              └───────────────────┘    │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ Router lights   │   NO    ┌───────────────────┐    │
│   │ normal?         │───────►│ Restart router     │    │
│   └────────┬────────┘        │ أعد تشغيل الراوتر  │    │
│            │ YES              └───────────────────┘    │
│            ▼                                             │
│   ┌─────────────────┐                                   │
│   │ Other devices   │   YES   ┌───────────────────┐    │
│   │ have internet?  │───────►│ Problem is with    │    │
│   └────────┬────────┘        │ THIS computer      │    │
│            │ NO               └───────────────────┘    │
│            ▼                                             │
│   Contact ISP - May be their issue                      │
│   اتصل بمزود الخدمة                                    │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Network Commands | أوامر الشبكة

```
┌─────────────────────────────────────────────────────────┐
│           USEFUL NETWORK COMMANDS                        │
│           أوامر الشبكة المفيدة                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   COMMAND             FUNCTION                          │
│   الأمر               الوظيفة                            │
│   ─────────────────────────────────────────────────     │
│                                                          │
│   ipconfig            View IP configuration             │
│                       عرض إعدادات IP                    │
│                                                          │
│   ipconfig /release   Release IP address                │
│   ipconfig /renew     تحرير وتجديد IP                   │
│                                                          │
│   ipconfig /flushdns  Clear DNS cache                   │
│                       مسح ذاكرة DNS                     │
│                                                          │
│   ping google.com     Test connectivity                 │
│                       اختبار الاتصال                    │
│                                                          │
│   tracert google.com  Trace route to destination        │
│                       تتبع المسار للوجهة               │
│                                                          │
│   netstat             Show network connections          │
│                       عرض اتصالات الشبكة               │
│                                                          │
│   nslookup domain     DNS lookup                        │
│                       البحث عن DNS                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 5. Diagnostic Tools | أدوات التشخيص

### Windows Built-in Tools | أدوات Windows المدمجة

```
┌─────────────────────────────────────────────────────────┐
│           WINDOWS DIAGNOSTIC TOOLS                       │
│           أدوات تشخيص Windows                           │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Tool                 Purpose         How to Access    │
│   الأداة              الغرض           كيفية الوصول     │
│   ─────────────────────────────────────────────────     │
│                                                          │
│   Task Manager        Process/         Ctrl+Shift+Esc   │
│   مدير المهام        Resources         أو Ctrl+Alt+Del  │
│                                                          │
│   Event Viewer        System logs      eventvwr.msc     │
│   عارض الأحداث       سجلات النظام                       │
│                                                          │
│   Device Manager      Hardware         devmgmt.msc      │
│   مدير الأجهزة       العتاد                              │
│                                                          │
│   Disk Management     Disk config      diskmgmt.msc     │
│   إدارة الأقراص     إعداد الأقراص                       │
│                                                          │
│   System Info         System details   msinfo32         │
│   معلومات النظام    تفاصيل النظام                       │
│                                                          │
│   Windows Memory      RAM test         mdsched.exe      │
│   Diagnostic          اختبار RAM                         │
│                                                          │
│   Reliability Monitor History          perfmon /rel     │
│   مراقب الموثوقية   السجل                              │
│                                                          │
│   SFC (System File    Fix system       sfc /scannow     │
│   Checker)            files                              │
│   فاحص ملفات النظام  إصلاح الملفات                      │
│                                                          │
│   DISM                Repair image     DISM /Online     │
│                                        /Cleanup-Image   │
│                                        /RestoreHealth   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 6. Preventive Maintenance | الصيانة الوقائية

```
┌─────────────────────────────────────────────────────────┐
│           PREVENTIVE MAINTENANCE CHECKLIST               │
│           قائمة الصيانة الوقائية                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   📅 DAILY | يومياً:                                     │
│   ☐ Run antivirus scan                                  │
│   ☐ Backup critical files                               │
│                                                          │
│   📅 WEEKLY | أسبوعياً:                                  │
│   ☐ Clear temporary files                               │
│   ☐ Check for updates                                   │
│   ☐ Review startup programs                             │
│                                                          │
│   📅 MONTHLY | شهرياً:                                   │
│   ☐ Full system backup                                  │
│   ☐ Defragment HDD (not SSD)                           │
│   ☐ Clean browser cache                                 │
│   ☐ Update drivers                                      │
│   ☐ Check disk health                                   │
│                                                          │
│   📅 QUARTERLY | ربع سنوياً:                             │
│   ☐ Physical cleaning (dust removal)                    │
│   ☐ Check hardware temperatures                         │
│   ☐ Verify backup integrity                             │
│   ☐ Review security settings                            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📝 Key Terms | المصطلحات الرئيسية

| English | العربية | Definition |
|---------|---------|------------|
| POST | اختبار التشغيل الذاتي | Power-On Self-Test |
| BSOD | شاشة الموت الزرقاء | Blue Screen of Death |
| Safe Mode | الوضع الآمن | Windows diagnostic mode |
| Device Driver | تعريف الجهاز | Hardware control software |
| System Restore | استعادة النظام | Return to previous state |
| Task Manager | مدير المهام | Process monitoring tool |
| Event Viewer | عارض الأحداث | System log viewer |
| Defragmentation | إلغاء التجزئة | HDD optimization |
| Beep Code | رمز الصوت | POST error indicators |
| Thermal Paste | معجون حراري | CPU heat transfer compound |

---

## 📖 Review Questions | أسئلة المراجعة

1. What are the six steps of the troubleshooting process?
   ما هي الخطوات الست لعملية استكشاف الأخطاء؟

2. What does a continuous beep during POST indicate?
   ماذا يشير الصوت المتواصل أثناء POST؟

3. How do you access Safe Mode in Windows?
   كيف تصل إلى الوضع الآمن في Windows؟

4. What command would you use to test network connectivity?
   ما الأمر الذي تستخدمه لاختبار الاتصال بالشبكة؟

5. List three causes of computer overheating.
   اذكر ثلاثة أسباب لارتفاع حرارة الحاسوب.

---

## 🔜 Next Week Preview | معاينة الأسبوع القادم

**Week 7**: Mid-Term Exam
**الأسبوع 7**: الامتحان النصفي
