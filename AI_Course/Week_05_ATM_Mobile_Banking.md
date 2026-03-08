# Week 5: ATM, Mobile Banking, and Online Transactions
# الأسبوع الخامس: الصراف الآلي، الخدمات المصرفية عبر الجوال، والمعاملات الإلكترونية

---

## 📚 Learning Objectives | أهداف التعلم

By the end of this lecture, students will be able to:
- Understand ATM technology and operations
- Explain mobile banking features and security
- Describe the process of online transactions
- Identify best practices for secure electronic banking

---

## 1. ATM (Automated Teller Machine) | الصراف الآلي

### 1.1 Definition & History | التعريف والتاريخ

**ATM** is an electronic banking outlet that allows customers to complete basic transactions without the aid of a branch representative or teller.

**الصراف الآلي** هو منفذ مصرفي إلكتروني يتيح للعملاء إتمام المعاملات الأساسية دون الحاجة إلى ممثل الفرع أو الصراف.

```
┌─────────────────────────────────────────────────────────┐
│                    ATM HISTORY TIMELINE                  │
│                   الخط الزمني لتاريخ ATM                │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1967 ──► First ATM installed (London, UK)             │
│            أول صراف آلي (لندن، المملكة المتحدة)         │
│                                                          │
│   1969 ──► Magnetic stripe cards introduced             │
│            إدخال بطاقات الشريط المغناطيسي               │
│                                                          │
│   1970s ─► ATMs spread globally                         │
│            انتشار الصرافات الآلية عالمياً               │
│                                                          │
│   1990s ─► Network connectivity                         │
│            الاتصال الشبكي                               │
│                                                          │
│   2000s ─► Advanced features (deposits, transfers)      │
│            ميزات متقدمة (إيداع، تحويل)                  │
│                                                          │
│   2020s ─► Contactless, biometric, video ATMs           │
│            بدون تلامس، حيوية، ATM بالفيديو              │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 1.2 ATM Components | مكونات الصراف الآلي

```
┌─────────────────────────────────────────────────────────┐
│                   ATM COMPONENTS                         │
│                  مكونات الصراف الآلي                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌─────────────────────────────────────────────┐       │
│   │                 📺 DISPLAY                   │       │
│   │              شاشة العرض                      │       │
│   ├─────────────────────────────────────────────┤       │
│   │   ┌─────────┐               ┌─────────────┐ │       │
│   │   │ 💳 CARD │               │ 🧾 RECEIPT  │ │       │
│   │   │ READER  │               │   PRINTER   │ │       │
│   │   │قارئ البطاقة│             │طابعة الإيصال│ │       │
│   │   └─────────┘               └─────────────┘ │       │
│   ├─────────────────────────────────────────────┤       │
│   │              ⌨️ KEYPAD / PIN PAD             │       │
│   │               لوحة المفاتيح/PIN              │       │
│   ├─────────────────────────────────────────────┤       │
│   │               💵 CASH DISPENSER              │       │
│   │                  موزع النقود                 │       │
│   ├─────────────────────────────────────────────┤       │
│   │              📥 DEPOSIT SLOT                 │       │
│   │                فتحة الإيداع                  │       │
│   └─────────────────────────────────────────────┘       │
│                                                          │
│   INTERNAL COMPONENTS | المكونات الداخلية:              │
│   🖥️ Computer/CPU    📡 Network Card    🔐 Safe         │
│   💾 Storage         🔌 Power Supply    📹 Camera       │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 1.3 ATM Transaction Flow | مسار معاملة الصراف الآلي

```
┌─────────────────────────────────────────────────────────┐
│               ATM WITHDRAWAL PROCESS                     │
│               عملية السحب من الصراف                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1. INSERT CARD        ──►  Card data read             │
│      أدخل البطاقة           قراءة بيانات البطاقة        │
│            │                                             │
│            ▼                                             │
│   2. ENTER PIN          ──►  PIN encrypted              │
│      أدخل الـ PIN            تشفير PIN                  │
│            │                                             │
│            ▼                                             │
│   3. SELECT TRANSACTION ──►  User choice                │
│      اختر المعاملة           اختيار المستخدم            │
│            │                                             │
│            ▼                                             │
│   4. ENTER AMOUNT       ──►  Amount validated           │
│      أدخل المبلغ             التحقق من المبلغ           │
│            │                                             │
│            ▼                                             │
│   5. BANK AUTHORIZATION ──►  Real-time verification     │
│      تفويض البنك             التحقق اللحظي             │
│            │                                             │
│            ▼                                             │
│   6. CASH DISPENSED     ──►  Money released             │
│      صرف النقود              إخراج المال                │
│            │                                             │
│            ▼                                             │
│   7. RECEIPT/CARD       ──►  Transaction complete       │
│      الإيصال/البطاقة         اكتمال المعاملة            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 1.4 ATM Services | خدمات الصراف الآلي

| Service | الخدمة | Description |
|---------|--------|-------------|
| **Cash Withdrawal** | سحب نقدي | Withdraw money |
| **Balance Inquiry** | استعلام الرصيد | Check balance |
| **Mini Statement** | كشف مختصر | Recent transactions |
| **Cash Deposit** | إيداع نقدي | Deposit money |
| **Fund Transfer** | تحويل أموال | Transfer between accounts |
| **Bill Payment** | دفع الفواتير | Pay utilities |
| **PIN Change** | تغيير PIN | Change PIN code |
| **Cheque Deposit** | إيداع شيكات | Deposit checks |
| **Cardless Cash** | سحب بدون بطاقة | Using OTP/QR |

---

### 1.5 ATM Security | أمان الصراف الآلي

```
┌─────────────────────────────────────────────────────────┐
│                  ATM SECURITY LAYERS                     │
│                  طبقات أمان الصراف                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   PHYSICAL SECURITY | الأمان المادي                      │
│   ├── 📹 CCTV surveillance                              │
│   ├── 🔐 Reinforced safe                                │
│   ├── 💡 Well-lit location                              │
│   └── 🚨 Alarm systems                                  │
│                                                          │
│   CARD SECURITY | أمان البطاقة                           │
│   ├── 💳 EMV chip technology                            │
│   ├── 🔒 Magnetic stripe encryption                     │
│   └── 📡 Contactless NFC                                │
│                                                          │
│   DATA SECURITY | أمان البيانات                          │
│   ├── 🔐 PIN encryption (Triple DES)                    │
│   ├── 🌐 Secure network (SSL/TLS)                       │
│   └── 🔄 Session timeout                                │
│                                                          │
│   FRAUD PREVENTION | منع الاحتيال                        │
│   ├── 📹 Skimmer detection                              │
│   ├── 🚫 Card retention                                 │
│   └── 📱 SMS alerts                                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 2. Mobile Banking | الخدمات المصرفية عبر الجوال

### 2.1 Definition | التعريف

**Mobile Banking** is the use of a smartphone or other mobile device to perform online banking tasks such as monitoring account balance, transferring funds, and paying bills.

**الخدمات المصرفية عبر الجوال** هي استخدام الهاتف الذكي أو أي جهاز محمول آخر لأداء المهام المصرفية عبر الإنترنت مثل مراقبة الرصيد وتحويل الأموال ودفع الفواتير.

```
┌─────────────────────────────────────────────────────────┐
│              MOBILE BANKING EVOLUTION                    │
│              تطور الخدمات المصرفية عبر الجوال           │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   📱 SMS BANKING     ──►    📲 WAP BANKING              │
│   (2000s)                   (2005s)                     │
│   الرسائل النصية              WAP                        │
│         │                        │                       │
│         ▼                        ▼                       │
│   📱 APP BANKING     ──►    📱 SMART BANKING            │
│   (2010s)                   (2020s)                     │
│   التطبيقات                 البنك الذكي                  │
│                                                          │
│   Features Evolution:                                    │
│   • Basic ─► Balance, Mini-statement                    │
│   • Advanced ─► Transfers, Bill payment                 │
│   • Smart ─► AI, Biometrics, Voice banking              │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.2 Mobile Banking Features | ميزات الخدمات المصرفية عبر الجوال

```
┌─────────────────────────────────────────────────────────┐
│            MOBILE BANKING SERVICES                       │
│            خدمات الجوال المصرفية                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │
│   │ 💰 ACCOUNT  │  │ 💸 TRANSFER │  │ 📄 BILL PAY │     │
│   │   SERVICES  │  │   SERVICES  │  │   SERVICES  │     │
│   │ خدمات الحساب│  │ خدمات التحويل│  │ دفع الفواتير│     │
│   │             │  │             │  │             │     │
│   │ • Balance   │  │ • P2P       │  │ • Utilities │     │
│   │ • Statement │  │ • Bank-Bank │  │ • Mobile    │     │
│   │ • Alerts    │  │ • Int'l     │  │ • Govt fees │     │
│   └─────────────┘  └─────────────┘  └─────────────┘     │
│                                                          │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │
│   │ 💳 CARD     │  │ 📊 INVEST   │  │ 🎯 OTHER    │     │
│   │   CONTROL   │  │   SERVICES  │  │   FEATURES  │     │
│   │ إدارة البطاقة│  │ الاستثمار   │  │ ميزات أخرى │     │
│   │             │  │             │  │             │     │
│   │ • Block     │  │ • Stocks    │  │ • QR Pay    │     │
│   │ • Limits    │  │ • Mutual    │  │ • Cardless  │     │
│   │ • PIN       │  │ • Savings   │  │ • Chat      │     │
│   └─────────────┘  └─────────────┘  └─────────────┘     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.3 Mobile Payment Methods | طرق الدفع عبر الجوال

```
┌─────────────────────────────────────────────────────────┐
│              MOBILE PAYMENT TYPES                        │
│               أنواع الدفع بالجوال                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   📡 NFC PAYMENTS            🔳 QR CODE PAYMENTS        │
│   الدفع بـ NFC               الدفع بـ QR                │
│   ┌─────────┐                ┌─────────┐                │
│   │   📱    │◄──────────────►│   📱    │                │
│   │   ↕️    │                │  📷     │                │
│   │   💳    │                │  ▢▢▢    │                │
│   └─────────┘                └─────────┘                │
│   Tap to pay                 Scan to pay                │
│   Examples:                  Examples:                  │
│   Apple Pay, Samsung Pay     Alipay, WeChat Pay        │
│   Google Pay                 Mada Pay QR               │
│                                                          │
│   📱 IN-APP PAYMENTS         💬 P2P PAYMENTS            │
│   الدفع داخل التطبيق          الدفع من شخص لشخص         │
│   ┌─────────┐                ┌─────────┐                │
│   │  🛒 App │                │ 👤 → 👤 │                │
│   │  Buy Now│                │ Send $$ │                │
│   │   $$$   │                │         │                │
│   └─────────┘                └─────────┘                │
│   Examples:                  Examples:                  │
│   Amazon, Uber               Venmo, PayPal              │
│                              STC Pay                    │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.4 Mobile Banking Security | أمان الخدمات المصرفية عبر الجوال

```
┌─────────────────────────────────────────────────────────┐
│           MOBILE BANKING SECURITY FEATURES               │
│           ميزات أمان الخدمات المصرفية                   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   🔐 AUTHENTICATION METHODS | طرق المصادقة               │
│   ┌─────────────────────────────────────────────────┐   │
│   │                                                 │   │
│   │  🔑 PIN/          👆 BIOMETRIC      📱 DEVICE   │   │
│   │  PASSWORD         البصمات الحيوية   BINDING    │   │
│   │  كلمة السر                          ربط الجهاز │   │
│   │                                                 │   │
│   │  👁️ FACE ID       📧 OTP            📍 GEO-    │   │
│   │  التعرف بالوجه    رمز لمرة واحدة     LOCATION   │   │
│   │                                      الموقع     │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   🛡️ SECURITY FEATURES | ميزات الأمان                   │
│   ├── 🔒 End-to-end encryption                          │
│   ├── ⏰ Session timeout                                │
│   ├── 🚫 Jailbreak/Root detection                       │
│   ├── 📱 Device registration                            │
│   ├── 🔔 Transaction alerts                             │
│   └── ❌ Remote wipe capability                         │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 3. Online Transactions | المعاملات الإلكترونية

### 3.1 Online Transaction Process | عملية المعاملة الإلكترونية

```
┌─────────────────────────────────────────────────────────┐
│          ONLINE PAYMENT TRANSACTION FLOW                 │
│            مسار معاملة الدفع الإلكتروني                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1. CUSTOMER        2. MERCHANT         3. GATEWAY     │
│      العميل             التاجر             البوابة      │
│      👤                 🏪                 🔐            │
│       │                  │                  │           │
│       │ Enters card      │                  │           │
│       │ details          │                  │           │
│       └─────────────────►│                  │           │
│                          │ Sends encrypted  │           │
│                          │ transaction      │           │
│                          └─────────────────►│           │
│                                             │           │
│   4. PROCESSOR       5. CARD NETWORK     6. ISSUING    │
│      المعالج           شبكة البطاقات       BANK       │
│      ⚙️                 💳                 البنك المصدر │
│       │                  │                 🏦            │
│       │◄─────────────────│◄────────────────│            │
│       │                  │                 │            │
│       │  Transaction     │                 │            │
│       │  authorized      │  Verify funds   │            │
│       │  or declined     │  & approve      │            │
│       │                  │                 │            │
│       ▼                  ▼                 ▼            │
│   Transaction result returned to merchant & customer    │
│         إرجاع نتيجة المعاملة للتاجر والعميل            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 3.2 3D Secure | التحقق الثلاثي الأبعاد

```
┌─────────────────────────────────────────────────────────┐
│                3D SECURE AUTHENTICATION                  │
│               مصادقة 3D Secure                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Standard Online Payment:                               │
│   الدفع الإلكتروني العادي:                               │
│   Customer ─► Merchant ─► Bank                          │
│   (2 parties)                                           │
│                                                          │
│   3D Secure Payment:                                     │
│   الدفع بـ 3D Secure:                                    │
│   Customer ─► Merchant ─► Issuing Bank ─► Card Network  │
│   (3 parties = 3 domains)                               │
│                                                          │
│   ┌──────────────────────────────────────────────────┐  │
│   │                VERIFICATION POP-UP               │  │
│   │                  نافذة التحقق                    │  │
│   │  ┌────────────────────────────────────────────┐ │  │
│   │  │ 🏦 Your Bank Name                          │ │  │
│   │  │                                            │ │  │
│   │  │ Please verify your purchase                │ │  │
│   │  │ Amount: $150.00                            │ │  │
│   │  │ Merchant: Amazon.com                       │ │  │
│   │  │                                            │ │  │
│   │  │ Enter OTP sent to ***456: [      ]         │ │  │
│   │  │                                            │ │  │
│   │  │         [Verify] [Cancel]                  │ │  │
│   │  └────────────────────────────────────────────┘ │  │
│   └──────────────────────────────────────────────────┘  │
│                                                          │
│   Brand Names:                                           │
│   VISA ─► Verified by Visa                              │
│   Mastercard ─► Mastercard SecureCode                   │
│   AMEX ─► SafeKey                                       │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 3.3 Payment Security Standards | معايير أمان الدفع

| Standard | المعيار | Purpose | Key Requirements |
|----------|---------|---------|------------------|
| **PCI DSS** | معيار أمان بطاقات الدفع | Protect card data | 12 security requirements |
| **EMV** | معيار الشريحة | Chip card security | Chip + PIN/Signature |
| **Tokenization** | الترميز | Replace card numbers | Token instead of PAN |
| **Point-to-Point Encryption (P2PE)** | التشفير من نقطة لنقطة | Encrypt at point of entry | Hardware encryption |

---

## 4. Best Practices for Secure Banking | أفضل ممارسات الأمان المصرفي

### For ATM Usage | لاستخدام الصراف الآلي

```
┌─────────────────────────────────────────────────────────┐
│               ATM SAFETY TIPS                            │
│              نصائح أمان الصراف الآلي                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ✅ DO | افعل:                                          │
│   • Cover keypad when entering PIN                      │
│   • Use ATMs in well-lit, secure locations              │
│   • Check for suspicious devices (skimmers)             │
│   • Take receipt or decline printed receipt             │
│   • Be aware of surroundings                            │
│                                                          │
│   ❌ DON'T | لا تفعل:                                    │
│   • Share PIN with anyone                               │
│   • Write PIN on card                                   │
│   • Count money at ATM                                  │
│   • Accept help from strangers                          │
│   • Leave card in machine                               │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### For Mobile Banking | للخدمات المصرفية عبر الجوال

| Tip | النصيحة |
|-----|---------|
| Download official bank app only | حمل تطبيق البنك الرسمي فقط |
| Keep device OS updated | حافظ على تحديث نظام التشغيل |
| Use strong device lock | استخدم قفل قوي للجهاز |
| Avoid public Wi-Fi for banking | تجنب الـ Wi-Fi العام للمعاملات |
| Enable transaction alerts | فعّل تنبيهات المعاملات |
| Log out after each session | سجل الخروج بعد كل جلسة |
| Don't save passwords | لا تحفظ كلمات المرور |
| Install mobile security app | ثبت تطبيق أمان للجوال |

### For Online Transactions | للمعاملات الإلكترونية

| Tip | النصيحة |
|-----|---------|
| Verify HTTPS (🔒) | تحقق من HTTPS |
| Use secure payment methods | استخدم طرق دفع آمنة |
| Check merchant reputation | تحقق من سمعة التاجر |
| Keep records of transactions | احتفظ بسجلات المعاملات |
| Review statements regularly | راجع الكشوفات بانتظام |
| Use virtual cards when possible | استخدم البطاقات الافتراضية |
| Enable 3D Secure | فعّل 3D Secure |

---

## 📝 Key Terms | المصطلحات الرئيسية

| English | العربية | Definition |
|---------|---------|------------|
| ATM | صراف آلي | Automated Teller Machine |
| PIN | رقم التعريف الشخصي | Personal Identification Number |
| NFC | الاتصال قريب المدى | Near Field Communication |
| OTP | رمز لمرة واحدة | One-Time Password |
| EMV | شريحة EMV | Chip card standard |
| Skimming | القشط | Stealing card data at ATM |
| 3D Secure | التحقق الثلاثي | Additional online verification |
| Tokenization | الترميز | Replacing card number with token |
| P2P | من شخص لشخص | Peer-to-Peer transfer |
| Cardless | بدون بطاقة | ATM withdrawal without card |

---

## 📖 Review Questions | أسئلة المراجعة

1. What are the main components of an ATM machine?
   ما هي المكونات الرئيسية لجهاز الصراف الآلي؟

2. Explain the process of a typical ATM withdrawal transaction.
   اشرح عملية السحب النموذجية من الصراف الآلي.

3. What security features are used in mobile banking?
   ما هي ميزات الأمان المستخدمة في الخدمات المصرفية عبر الجوال؟

4. Describe how 3D Secure adds security to online transactions.
   صف كيف يضيف 3D Secure الأمان للمعاملات الإلكترونية.

5. List five safety tips for using ATMs.
   اذكر خمس نصائح أمان لاستخدام الصراف الآلي.

---

## 🔜 Next Week Preview | معاينة الأسبوع القادم

**Week 6**: Computer Troubleshooting: Common Issues and Solutions
**الأسبوع 6**: استكشاف أخطاء الحاسوب وإصلاحها: المشاكل الشائعة والحلول
