# Week 2: Types of Networks: LAN, WAN, and Basic Components
# الأسبوع الثاني: أنواع الشبكات: LAN, WAN والمكونات الأساسية

---

## 📚 Learning Objectives | أهداف التعلم

By the end of this lecture, students will be able to:
- Distinguish between different types of networks
- Understand LAN, WAN, MAN, and PAN
- Identify network components and their functions

---

## 1. Classification of Networks | تصنيف الشبكات

### By Geographic Coverage | حسب التغطية الجغرافية

```
┌────────────────────────────────────────────────────────────────┐
│                    NETWORK TYPES BY SIZE                        │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│   PAN          LAN            MAN              WAN              │
│   ◉            ◉◉◉           ◉◉◉◉◉         ◉◉◉◉◉◉◉◉◉          │
│   │            │              │              │                  │
│   ▼            ▼              ▼              ▼                  │
│ Personal    Building/       City          Countries/           │
│ (10m)       Campus          (50km)        Worldwide            │
│             (1km)                                               │
└────────────────────────────────────────────────────────────────┘
```

---

## 2. Personal Area Network (PAN) | شبكة المنطقة الشخصية

### Definition | التعريف
A network within an individual person's workspace, typically within a range of 10 meters.

شبكة ضمن مساحة عمل الفرد، عادة في نطاق 10 أمتار.

### Examples | أمثلة
- Bluetooth connection between phone and headphones
- USB connection between devices
- Wireless keyboard and mouse

### Characteristics | الخصائص
| Feature | الميزة | Description |
|---------|--------|-------------|
| Range | النطاق | Up to 10 meters |
| Speed | السرعة | Low to Medium |
| Cost | التكلفة | Very Low |
| Use | الاستخدام | Personal devices |

---

## 3. Local Area Network (LAN) | شبكة المنطقة المحلية

### Definition | التعريف
A network that connects computers and devices in a limited geographical area such as a home, office, school, or building.

شبكة تربط الحواسيب والأجهزة في منطقة جغرافية محدودة مثل المنزل أو المكتب أو المدرسة أو المبنى.

### LAN Architecture | هيكل الشبكة المحلية

```
                    ┌─────────────────────────────┐
                    │         INTERNET            │
                    └──────────────┬──────────────┘
                                   │
                            ┌──────┴──────┐
                            │   ROUTER    │
                            │   الموجه    │
                            └──────┬──────┘
                                   │
                            ┌──────┴──────┐
                            │   SWITCH    │
                            │   المبدّل   │
                            └──────┬──────┘
                    ┌──────────────┼──────────────┐
                    │              │              │
              ┌─────┴─────┐  ┌─────┴─────┐  ┌─────┴─────┐
              │    PC1    │  │    PC2    │  │  Printer  │
              └───────────┘  └───────────┘  └───────────┘
```

### LAN Characteristics | خصائص الشبكة المحلية

| Feature | الميزة | Description |
|---------|--------|-------------|
| Range | النطاق | Up to 1 km (building/campus) |
| Speed | السرعة | 100 Mbps - 10 Gbps |
| Ownership | الملكية | Private (single organization) |
| Cost | التكلفة | Moderate |
| Latency | التأخير | Very Low |
| Error Rate | معدل الخطأ | Very Low |

### LAN Technologies | تقنيات LAN
- **Ethernet** (IEEE 802.3) - Most common wired LAN
- **Wi-Fi** (IEEE 802.11) - Wireless LAN
- **Token Ring** (Outdated)

### Ethernet Cable Types | أنواع كابلات الإيثرنت

| Category | السرعة | الاستخدام |
|----------|--------|-----------|
| Cat 5 | 100 Mbps | Basic networks |
| Cat 5e | 1 Gbps | Standard |
| Cat 6 | 10 Gbps | High-speed |
| Cat 6a | 10 Gbps | Data centers |
| Cat 7 | 10+ Gbps | Enterprise |

---

## 4. Metropolitan Area Network (MAN) | شبكة المنطقة الحضرية

### Definition | التعريف
A network spanning a city or large campus, larger than LAN but smaller than WAN.

شبكة تغطي مدينة أو حرم جامعي كبير، أكبر من LAN وأصغر من WAN.

### Examples | أمثلة
- Cable TV networks
- City-wide Wi-Fi
- University campus networks
- Government networks within a city

### MAN Diagram | مخطط الشبكة الحضرية

```
    ┌─────────┐         ┌─────────┐         ┌─────────┐
    │ Bank 1  │         │ Bank 2  │         │ Bank 3  │
    │ (LAN)   │         │ (LAN)   │         │ (LAN)   │
    └────┬────┘         └────┬────┘         └────┬────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
                    ┌────────┴────────┐
                    │   MAN BACKBONE  │
                    │   العمود الفقري │
                    └────────┬────────┘
                             │
                    ┌────────┴────────┐
                    │   Main Office   │
                    │   المكتب الرئيسي│
                    └─────────────────┘
```

### MAN Characteristics | خصائص MAN

| Feature | الميزة | Description |
|---------|--------|-------------|
| Range | النطاق | Up to 50 km (city) |
| Speed | السرعة | 100 Mbps - 1 Gbps |
| Ownership | الملكية | Single or multiple organizations |
| Cost | التكلفة | High |

---

## 5. Wide Area Network (WAN) | شبكة المنطقة الواسعة

### Definition | التعريف
A network that spans large geographical distances - across cities, countries, or continents.

شبكة تمتد على مسافات جغرافية كبيرة - عبر المدن أو الدول أو القارات.

### The Largest WAN: The Internet | أكبر WAN: الإنترنت

```
    ┌─────────┐                                 ┌─────────┐
    │  USA    │═══════════════════════════════════│  ASIA   │
    │  LAN    │          INTERNET                │  LAN    │
    └─────────┘         (Global WAN)             └─────────┘
         ║                   ║                        ║
         ║                   ║                        ║
    ┌─────────┐         ┌─────────┐             ┌─────────┐
    │ EUROPE  │═════════│ MIDDLE  │═════════════│ AFRICA  │
    │  LAN    │         │  EAST   │             │  LAN    │
    └─────────┘         └─────────┘             └─────────┘
```

### WAN Characteristics | خصائص WAN

| Feature | الميزة | Description |
|---------|--------|-------------|
| Range | النطاق | Unlimited (worldwide) |
| Speed | السرعة | Variable (Kbps - Gbps) |
| Ownership | الملكية | Multiple organizations/ISPs |
| Cost | التكلفة | Very High |
| Latency | التأخير | Higher than LAN |
| Error Rate | معدل الخطأ | Higher than LAN |

### WAN Technologies | تقنيات WAN
- **Leased Lines** - Dedicated connections
- **MPLS** - Multi-Protocol Label Switching
- **VPN** - Virtual Private Network
- **Satellite** - For remote areas
- **Fiber Optic** - High-speed backbone

---

## 6. Comparison Table | جدول المقارنة

| Feature | PAN | LAN | MAN | WAN |
|---------|-----|-----|-----|-----|
| **Range** النطاق | ~10m | ~1km | ~50km | Unlimited |
| **Speed** السرعة | Low | Very High | High | Variable |
| **Ownership** الملكية | Personal | Private | Mixed | Public |
| **Cost** التكلفة | Very Low | Low | High | Very High |
| **Example** مثال | Bluetooth | Office | City | Internet |
| **Error Rate** | Very Low | Low | Medium | Higher |
| **Latency** التأخير | Very Low | Low | Medium | High |

---

## 7. Network Devices Deep Dive | الأجهزة الشبكية بالتفصيل

### 7.1 Router (الموجه)

```
┌─────────────────────────────────────────┐
│              ROUTER                      │
│  ┌─────┐  ┌─────┐  ┌─────┐  ┌─────┐    │
│  │WAN  │  │LAN 1│  │LAN 2│  │LAN 3│    │
│  └──┬──┘  └──┬──┘  └──┬──┘  └──┬──┘    │
└─────┼────────┼───────┼────────┼─────────┘
      │        │       │        │
   Internet  Device1  Device2  Device3
```

**Functions | الوظائف:**
- Routes data between different networks
- Assigns IP addresses (DHCP)
- Network Address Translation (NAT)
- Firewall capabilities

### 7.2 Switch (المبدّل)

**Functions | الوظائف:**
- Connects multiple devices in a LAN
- Learns MAC addresses
- Forwards packets to specific devices
- Full-duplex communication

### 7.3 Hub (الموزع) - Legacy

**Functions | الوظائف:**
- Simple broadcast device
- Sends data to all connected devices
- No intelligence
- Rarely used today

### 7.4 Access Point (نقطة الوصول)

**Functions | الوظائف:**
- Provides wireless connectivity
- Bridges wired and wireless networks
- Supports multiple wireless clients

---

## 8. IP Addressing Basics | أساسيات عناوين IP

### IPv4 Address Structure | هيكل عنوان IPv4

```
        192  .  168  .  1    .  100
         │       │      │       │
    ┌────┴───┐ ┌─┴─┐ ┌──┴──┐ ┌──┴──┐
    │ Octet 1│ │ 2 │ │  3  │ │  4  │
    └────────┘ └───┘ └─────┘ └─────┘
    
    Network Portion    │   Host Portion
    جزء الشبكة         │   جزء المضيف
```

### IP Address Classes | فئات عناوين IP

| Class | First Octet | Default Mask | Use |
|-------|-------------|--------------|-----|
| A | 1-126 | 255.0.0.0 | Large networks |
| B | 128-191 | 255.255.0.0 | Medium networks |
| C | 192-223 | 255.255.255.0 | Small networks |
| D | 224-239 | - | Multicast |
| E | 240-255 | - | Experimental |

### Private IP Ranges | نطاقات IP الخاصة

| Class | Range | الاستخدام |
|-------|-------|-----------|
| A | 10.0.0.0 - 10.255.255.255 | Large enterprises |
| B | 172.16.0.0 - 172.31.255.255 | Medium networks |
| C | 192.168.0.0 - 192.168.255.255 | Home/small office |

---

## 📝 Key Terms | المصطلحات الرئيسية

| English | العربية | Definition |
|---------|---------|------------|
| LAN | شبكة محلية | Local Area Network |
| WAN | شبكة واسعة | Wide Area Network |
| MAN | شبكة حضرية | Metropolitan Area Network |
| PAN | شبكة شخصية | Personal Area Network |
| Ethernet | إيثرنت | Wired LAN technology |
| Wi-Fi | واي فاي | Wireless networking |
| IP Address | عنوان IP | Unique network identifier |
| MAC Address | عنوان MAC | Hardware address |
| Gateway | البوابة | Network exit point |
| Subnet | الشبكة الفرعية | Network subdivision |

---

## 📖 Review Questions | أسئلة المراجعة

1. What is the difference between LAN and WAN?
   ما الفرق بين LAN و WAN؟

2. Give three examples of LAN usage.
   أعط ثلاثة أمثلة على استخدام الشبكة المحلية.

3. What is the typical range of a MAN?
   ما هو النطاق النموذجي لشبكة MAN؟

4. Explain the function of a router.
   اشرح وظيفة الموجه (Router).

5. What is the difference between a switch and a hub?
   ما الفرق بين المبدّل والموزع؟

6. What are private IP addresses used for?
   فيما تُستخدم عناوين IP الخاصة؟

---

## 🔜 Next Week Preview | معاينة الأسبوع القادم

**Week 3**: Network Threats and Security Measures
**الأسبوع 3**: تهديدات الشبكات وإجراءات الأمان
