# Week 1: Introduction to Networking and Network Security
# الأسبوع الأول: مقدمة في الشبكات وأمن الشبكات

---

## 📚 Learning Objectives | أهداف التعلم

By the end of this lecture, students will be able to:
- Define computer networks and their importance
- Understand the basic concepts of network security
- Identify the main components of a network

في نهاية هذه المحاضرة، سيتمكن الطلاب من:
- تعريف شبكات الحاسوب وأهميتها
- فهم المفاهيم الأساسية لأمن الشبكات
- تحديد المكونات الرئيسية للشبكة

---

## 1. What is a Computer Network? | ما هي شبكة الحاسوب؟

### Definition | التعريف
A computer network is a collection of interconnected devices (computers, servers, smartphones, etc.) that can communicate and share resources with each other.

شبكة الحاسوب هي مجموعة من الأجهزة المترابطة (حواسيب، خوادم، هواتف ذكية، إلخ) التي يمكنها التواصل ومشاركة الموارد مع بعضها البعض.

### Why Do We Need Networks? | لماذا نحتاج الشبكات؟

| Benefit | الفائدة | Description |
|---------|---------|-------------|
| Resource Sharing | مشاركة الموارد | Share printers, files, and internet connections |
| Communication | التواصل | Email, video calls, instant messaging |
| Data Storage | تخزين البيانات | Centralized data backup and access |
| Cost Efficiency | توفير التكاليف | Share expensive hardware and software |
| Collaboration | التعاون | Work together on projects in real-time |

---

## 2. Basic Network Components | مكونات الشبكة الأساسية

### 2.1 Hardware Components | المكونات المادية

```
┌─────────────────────────────────────────────────────────────┐
│                    NETWORK COMPONENTS                        │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐  │
│  │ Computer│────│ Switch  │────│ Router  │────│ Internet│  │
│  │   PC    │    │         │    │         │    │         │  │
│  └─────────┘    └─────────┘    └─────────┘    └─────────┘  │
│       │              │              │              │        │
│  ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐  │
│  │ Laptop  │    │  Hub    │    │ Modem   │    │ Server  │  │
│  └─────────┘    └─────────┘    └─────────┘    └─────────┘  │
└─────────────────────────────────────────────────────────────┘
```

| Component | المكون | Function | الوظيفة |
|-----------|--------|----------|---------|
| **Router** | الموجه | Connects different networks | يربط شبكات مختلفة |
| **Switch** | المبدّل | Connects devices in same network | يربط أجهزة في نفس الشبكة |
| **Hub** | الموزع | Basic device connector (outdated) | موصل أجهزة بسيط (قديم) |
| **Modem** | المودم | Converts digital to analog signals | يحول الإشارات الرقمية لتناظرية |
| **NIC** | بطاقة الشبكة | Network Interface Card | واجهة اتصال الجهاز بالشبكة |
| **Cables** | الكابلات | Physical connection medium | وسيط الاتصال المادي |

### 2.2 Software Components | المكونات البرمجية

- **Operating System** | نظام التشغيل: Windows, Linux, macOS
- **Network Protocols** | بروتوكولات الشبكة: TCP/IP, HTTP, FTP
- **Network Drivers** | برامج تشغيل الشبكة
- **Security Software** | برامج الأمان: Firewall, Antivirus

---

## 3. Introduction to Network Security | مقدمة في أمن الشبكات

### 3.1 What is Network Security? | ما هو أمن الشبكات؟

Network security refers to the policies, practices, and technologies designed to protect the integrity, confidentiality, and accessibility of computer networks and data.

أمن الشبكات يشير إلى السياسات والممارسات والتقنيات المصممة لحماية سلامة وسرية وتوفر شبكات الحاسوب والبيانات.

### 3.2 The CIA Triad | مثلث CIA

```
                    ┌─────────────────┐
                    │ CONFIDENTIALITY │
                    │     السرية      │
                    └────────▲────────┘
                            ╱ ╲
                           ╱   ╲
                          ╱     ╲
         ┌───────────────╱       ╲───────────────┐
         │    INTEGRITY           AVAILABILITY   │
         │    السلامة              التوفر       │
         └───────────────────────────────────────┘
```

| Principle | المبدأ | Description |
|-----------|--------|-------------|
| **Confidentiality** | السرية | Only authorized users can access data |
| **Integrity** | السلامة | Data cannot be altered without detection |
| **Availability** | التوفر | Systems and data are accessible when needed |

### 3.3 Common Security Threats | التهديدات الأمنية الشائعة

1. **Malware** | البرمجيات الخبيثة
   - Viruses, Worms, Trojans, Ransomware

2. **Phishing** | التصيد الاحتيالي
   - Fake emails/websites to steal information

3. **Man-in-the-Middle (MITM)** | هجوم الوسيط
   - Intercepting communications between two parties

4. **Denial of Service (DoS)** | هجوم حجب الخدمة
   - Overwhelming systems with traffic

5. **Password Attacks** | هجمات كلمات المرور
   - Brute force, dictionary attacks

---

## 4. Basic Security Measures | إجراءات الأمان الأساسية

### 4.1 Authentication | المصادقة
- Passwords
- Two-Factor Authentication (2FA)
- Biometrics (fingerprint, face recognition)

### 4.2 Encryption | التشفير
- Converting data into unreadable format
- SSL/TLS for web security
- VPN for secure connections

### 4.3 Firewalls | جدران الحماية
- Monitor and filter network traffic
- Block unauthorized access
- Rule-based security

### 4.4 Antivirus Software | برامج مكافحة الفيروسات
- Detect and remove malware
- Real-time protection
- Regular updates

---

## 5. Network Topologies | طوبولوجيا الشبكات

```
BUS TOPOLOGY                    STAR TOPOLOGY
الطوبولوجيا الخطية              الطوبولوجيا النجمية

 ─────┬────┬────┬────┬─────         ┌───┐
      │    │    │    │              │ 1 │
     [1]  [2]  [3]  [4]             └─┬─┘
                                      │
                                 ┌────┼────┐
RING TOPOLOGY                   [2]──[HUB]──[3]
الطوبولوجيا الحلقية                   │
                                     [4]
    ┌───[1]───┐
    │         │
   [4]       [2]               MESH TOPOLOGY
    │         │                الطوبولوجيا الشبكية
    └───[3]───┘
                                [1]───[2]
                                 │╲   ╱│
                                 │ ╲ ╱ │
                                 │  ╳  │
                                 │ ╱ ╲ │
                                [3]───[4]
```

---

## 📝 Key Terms | المصطلحات الرئيسية

| English | العربية | Definition |
|---------|---------|------------|
| Network | شبكة | Connected devices sharing resources |
| Protocol | بروتوكول | Rules for data communication |
| Firewall | جدار حماية | Security barrier for networks |
| Encryption | تشفير | Converting data to secure format |
| Authentication | مصادقة | Verifying user identity |
| Bandwidth | عرض النطاق | Data transfer capacity |
| IP Address | عنوان آي بي | Unique device identifier |
| LAN | شبكة محلية | Local Area Network |
| WAN | شبكة واسعة | Wide Area Network |

---

## 📖 Review Questions | أسئلة المراجعة

1. What is the main purpose of a computer network?
   ما هو الغرض الرئيسي من شبكة الحاسوب؟

2. List three benefits of networking.
   اذكر ثلاث فوائد للشبكات.

3. Explain the CIA triad in network security.
   اشرح مثلث CIA في أمن الشبكات.

4. What is the difference between a router and a switch?
   ما الفرق بين الموجه والمبدّل؟

5. Name three common network security threats.
   اذكر ثلاثة تهديدات أمنية شائعة للشبكات.

---

## 📚 Further Reading | قراءات إضافية

- "Computer Networking: A Top-Down Approach" - Kurose & Ross
- "Network Security Essentials" - William Stallings
- Cisco Networking Academy (netacad.com)

---

## 🔜 Next Week Preview | معاينة الأسبوع القادم

**Week 2**: Types of Networks: LAN, WAN, and Basic Components
**الأسبوع 2**: أنواع الشبكات: الشبكة المحلية، الشبكة الواسعة، والمكونات الأساسية
