# Week 8: Introduction to Artificial Intelligence: Definitions and History
# الأسبوع الثامن: مقدمة في الذكاء الاصطناعي: التعريفات والتاريخ

---

## 📚 Learning Objectives | أهداف التعلم

By the end of this lecture, students will be able to:
- Define Artificial Intelligence and related concepts
- Trace the historical development of AI
- Identify key milestones in AI research
- Distinguish between different types of AI

---

## 1. What is Artificial Intelligence? | ما هو الذكاء الاصطناعي؟

### 1.1 Definition | التعريف

**Artificial Intelligence (AI)** is the simulation of human intelligence processes by computer systems. These processes include learning, reasoning, problem-solving, perception, and language understanding.

**الذكاء الاصطناعي** هو محاكاة عمليات الذكاء البشري بواسطة أنظمة الحاسوب. تشمل هذه العمليات التعلم والاستدلال وحل المشكلات والإدراك وفهم اللغة.

```
┌─────────────────────────────────────────────────────────┐
│              WHAT IS AI? | ما هو الذكاء الاصطناعي؟       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│                    🧠 HUMAN                              │
│                   INTELLIGENCE                           │
│                   الذكاء البشري                          │
│                        │                                 │
│                        ▼                                 │
│              ┌─────────────────────┐                    │
│              │    SIMULATION       │                    │
│              │       محاكاة        │                    │
│              └─────────────────────┘                    │
│                        │                                 │
│                        ▼                                 │
│                   🤖 MACHINE                            │
│                   INTELLIGENCE                           │
│                   ذكاء الآلة                             │
│                                                          │
│   ┌───────────────────────────────────────────────────┐ │
│   │ AI = Machines that can:                           │ │
│   │ الذكاء الاصطناعي = آلات تستطيع:                   │ │
│   │                                                   │ │
│   │ • Learn from experience    التعلم من التجربة     │ │
│   │ • Adapt to new inputs      التكيف مع مدخلات جديدة│ │
│   │ • Perform human-like tasks أداء مهام شبيهة بالبشر │ │
│   └───────────────────────────────────────────────────┘ │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 1.2 Core Capabilities of AI | القدرات الأساسية للذكاء الاصطناعي

```
┌─────────────────────────────────────────────────────────┐
│               AI CORE CAPABILITIES                       │
│             القدرات الأساسية للذكاء الاصطناعي           │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   🎓 LEARNING              🔍 REASONING                 │
│   التعلم                   الاستدلال                    │
│   Acquiring knowledge      Drawing conclusions          │
│   from data                from information             │
│                                                          │
│   🧩 PROBLEM SOLVING       👁️ PERCEPTION                │
│   حل المشكلات              الإدراك                      │
│   Finding solutions        Understanding sensory        │
│   to complex issues        inputs (images, sounds)      │
│                                                          │
│   💬 LANGUAGE              🎯 PLANNING                  │
│   UNDERSTANDING            التخطيط                      │
│   فهم اللغة                Setting goals and            │
│   Processing natural       determining actions          │
│   language                                               │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 1.3 AI vs Human Intelligence | الذكاء الاصطناعي مقابل الذكاء البشري

| Aspect | AI | Human Intelligence |
|--------|-----|-------------------|
| **الجانب** | الذكاء الاصطناعي | الذكاء البشري |
| Speed | Very fast | Relatively slow |
| Accuracy | High (for trained tasks) | Variable |
| Learning | Requires large data | Can learn from few examples |
| Creativity | Limited | Highly creative |
| Emotions | No emotions | Emotional intelligence |
| Energy | High power consumption | Efficient |
| Fatigue | Never tired | Gets tired |
| Adaptability | Limited to training | Highly adaptable |

---

## 2. Types of Artificial Intelligence | أنواع الذكاء الاصطناعي

### 2.1 Based on Capability | حسب القدرة

```
┌─────────────────────────────────────────────────────────┐
│              TYPES OF AI BY CAPABILITY                   │
│             أنواع الذكاء الاصطناعي حسب القدرة           │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   ┌─────────────────────────────────────────────────┐   │
│   │           🎯 NARROW AI (ANI)                    │   │
│   │           الذكاء الاصطناعي الضيق               │   │
│   │                                                 │   │
│   │   • Designed for ONE specific task              │   │
│   │   • All current AI is Narrow AI                 │   │
│   │   • Examples: Siri, Alexa, Chess engines        │   │
│   │   • مصمم لمهمة واحدة محددة                     │   │
│   │   ✅ EXISTS TODAY | موجود حالياً               │   │
│   └─────────────────────────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │           🧠 GENERAL AI (AGI)                   │   │
│   │           الذكاء الاصطناعي العام               │   │
│   │                                                 │   │
│   │   • Can perform ANY intellectual task           │   │
│   │   • Equal to human intelligence                 │   │
│   │   • Can reason, plan, learn, communicate        │   │
│   │   • يمكنه أداء أي مهمة فكرية                   │   │
│   │   ⏳ THEORETICAL | نظري                        │   │
│   └─────────────────────────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │           🚀 SUPER AI (ASI)                     │   │
│   │           الذكاء الاصطناعي الفائق              │   │
│   │                                                 │   │
│   │   • Surpasses human intelligence                │   │
│   │   • Self-aware and conscious                    │   │
│   │   • Hypothetical future scenario                │   │
│   │   • يتفوق على الذكاء البشري                   │   │
│   │   🔮 HYPOTHETICAL | افتراضي                    │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 2.2 Based on Functionality | حسب الوظيفة

```
┌─────────────────────────────────────────────────────────┐
│            TYPES OF AI BY FUNCTIONALITY                  │
│           أنواع الذكاء الاصطناعي حسب الوظيفة            │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   TYPE 1: REACTIVE MACHINES                             │
│   النوع 1: الآلات التفاعلية                             │
│   ┌─────────────────────────────────────────────────┐   │
│   │ • No memory, no past experience                 │   │
│   │ • React to current situations only              │   │
│   │ • Example: IBM Deep Blue (Chess)                │   │
│   │ • لا ذاكرة، تتفاعل مع الوضع الحالي فقط        │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   TYPE 2: LIMITED MEMORY                                │
│   النوع 2: الذاكرة المحدودة                             │
│   ┌─────────────────────────────────────────────────┐   │
│   │ • Can learn from past data                      │   │
│   │ • Memory is short-term                          │   │
│   │ • Example: Self-driving cars                    │   │
│   │ • تتعلم من البيانات السابقة                    │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   TYPE 3: THEORY OF MIND                                │
│   النوع 3: نظرية العقل                                  │
│   ┌─────────────────────────────────────────────────┐   │
│   │ • Understands emotions and intentions           │   │
│   │ • Can interact socially                         │   │
│   │ • Still in research phase                       │   │
│   │ • تفهم المشاعر والنوايا                        │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   TYPE 4: SELF-AWARE                                    │
│   النوع 4: الوعي الذاتي                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │ • Has consciousness and self-awareness          │   │
│   │ • Understands own existence                     │   │
│   │ • Purely hypothetical                           │   │
│   │ • لديها وعي وإدراك ذاتي                        │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 3. History of Artificial Intelligence | تاريخ الذكاء الاصطناعي

### 3.1 Timeline | الخط الزمني

```
┌─────────────────────────────────────────────────────────┐
│                  AI HISTORY TIMELINE                     │
│                  الخط الزمني لتاريخ AI                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1943 ──► McCulloch & Pitts: First neural network     │
│            model (mathematical model of neurons)         │
│            أول نموذج للشبكة العصبية                     │
│                                                          │
│   1950 ──► Alan Turing: "Computing Machinery and       │
│            Intelligence" - Turing Test proposed          │
│            آلان تورنغ: اختبار تورنغ                     │
│                                                          │
│   1956 ──► Dartmouth Conference: Term "Artificial      │
│            Intelligence" coined by John McCarthy         │
│            صياغة مصطلح "الذكاء الاصطناعي"               │
│            ⭐ BIRTH OF AI AS A FIELD                    │
│                                                          │
│   1966 ──► ELIZA: First chatbot created by MIT         │
│            إليزا: أول روبوت محادثة                      │
│                                                          │
│   1969 ──► Shakey: First mobile robot                  │
│            شايكي: أول روبوت متحرك                       │
│                                                          │
│   1974-1980 ► First AI Winter (funding cuts)           │
│                شتاء الذكاء الاصطناعي الأول              │
│                                                          │
│   1980s ──► Expert Systems boom                        │
│             ازدهار الأنظمة الخبيرة                       │
│                                                          │
│   1987-1993 ► Second AI Winter                         │
│                شتاء الذكاء الاصطناعي الثاني             │
│                                                          │
│   1997 ──► Deep Blue beats Kasparov (Chess)            │
│            ديب بلو يهزم كاسباروف                        │
│                                                          │
│   2011 ──► IBM Watson wins Jeopardy!                   │
│            واتسون يفوز بـ Jeopardy                      │
│                                                          │
│   2012 ──► Deep Learning breakthrough (ImageNet)       │
│            اختراق التعلم العميق                         │
│                                                          │
│   2016 ──► AlphaGo beats world Go champion             │
│            ألفاجو يهزم بطل العالم في غو                 │
│                                                          │
│   2020s ─► ChatGPT, DALL-E, Generative AI boom         │
│            ازدهار الذكاء الاصطناعي التوليدي            │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 3.2 Key Figures in AI | الشخصيات الرئيسية في الذكاء الاصطناعي

| Person | الشخص | Contribution | المساهمة |
|--------|-------|--------------|----------|
| **Alan Turing** | آلان تورنغ | Turing Test, foundations of computing | اختبار تورنغ، أسس الحوسبة |
| **John McCarthy** | جون مكارثي | Coined "AI", LISP language | صك المصطلح، لغة LISP |
| **Marvin Minsky** | مارفن مينسكي | Co-founder of MIT AI Lab | مؤسس مختبر AI في MIT |
| **Geoffrey Hinton** | جيفري هينتون | Deep Learning, Neural Networks | التعلم العميق |
| **Yann LeCun** | يان لوكون | Convolutional Neural Networks | الشبكات الالتفافية |
| **Andrew Ng** | أندرو نغ | Coursera, Google Brain | كورسيرا، Google Brain |

---

### 3.3 The Turing Test | اختبار تورنغ

```
┌─────────────────────────────────────────────────────────┐
│                   THE TURING TEST                        │
│                    اختبار تورنغ                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Proposed by Alan Turing in 1950                       │
│   اقترحه آلان تورنغ عام 1950                            │
│                                                          │
│   "Can machines think?" → "Can machines behave          │
│    intelligently?"                                       │
│   "هل تستطيع الآلات التفكير؟"                          │
│                                                          │
│   ┌─────────────────────────────────────────────────┐   │
│   │                                                 │   │
│   │   HUMAN         SCREEN/         MACHINE         │   │
│   │   JUDGE         BARRIER         OR HUMAN        │   │
│   │    👤      ──────║──────        🤖 / 👤         │   │
│   │   الحكم         الحاجز         آلة أو بشر       │   │
│   │                  ║                              │   │
│   │   Types          ║           Responds           │   │
│   │   questions      ║           يرد                │   │
│   │   يكتب أسئلة     ║                              │   │
│   │                                                 │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   RESULT: If the judge cannot reliably distinguish      │
│   between the human and the machine, the machine        │
│   is said to have passed the test.                      │
│                                                          │
│   النتيجة: إذا لم يستطع الحكم التمييز بين البشر        │
│   والآلة، يُقال أن الآلة اجتازت الاختبار               │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 4. Fields of AI | مجالات الذكاء الاصطناعي

```
┌─────────────────────────────────────────────────────────┐
│                   FIELDS OF AI                           │
│                  مجالات الذكاء الاصطناعي                │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   🎓 MACHINE LEARNING                                   │
│   التعلم الآلي                                          │
│   Systems that learn from data                          │
│                                                          │
│   🧠 DEEP LEARNING                                      │
│   التعلم العميق                                         │
│   Neural networks with many layers                      │
│                                                          │
│   💬 NATURAL LANGUAGE PROCESSING (NLP)                  │
│   معالجة اللغة الطبيعية                                 │
│   Understanding and generating human language           │
│                                                          │
│   👁️ COMPUTER VISION                                    │
│   الرؤية الحاسوبية                                      │
│   Interpreting visual information                       │
│                                                          │
│   🤖 ROBOTICS                                           │
│   الروبوتات                                             │
│   Physical machines with AI capabilities                │
│                                                          │
│   🎯 EXPERT SYSTEMS                                     │
│   الأنظمة الخبيرة                                       │
│   Systems mimicking human expertise                     │
│                                                          │
│   🎮 PLANNING & REASONING                               │
│   التخطيط والاستدلال                                    │
│   Decision making and strategy                          │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 5. Machine Learning Basics | أساسيات التعلم الآلي

### Types of Machine Learning | أنواع التعلم الآلي

```
┌─────────────────────────────────────────────────────────┐
│              MACHINE LEARNING TYPES                      │
│              أنواع التعلم الآلي                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   1️⃣ SUPERVISED LEARNING | التعلم الخاضع للإشراف       │
│   ┌─────────────────────────────────────────────────┐   │
│   │  Input/Output pairs (labeled data)              │   │
│   │  بيانات مصنفة مسبقاً                            │   │
│   │                                                 │   │
│   │  [🐱 Cat] [🐕 Dog] ─► Train ─► [❓] = 🐱        │   │
│   │                                                 │   │
│   │  Examples: Email spam detection, Image          │   │
│   │  classification, Price prediction               │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   2️⃣ UNSUPERVISED LEARNING | التعلم غير الخاضع للإشراف │
│   ┌─────────────────────────────────────────────────┐   │
│   │  No labels - find patterns in data              │   │
│   │  بدون تصنيف - اكتشاف الأنماط                   │   │
│   │                                                 │   │
│   │  [●●●○○○] ─► Train ─► Group A [●●●]             │   │
│   │                       Group B [○○○]             │   │
│   │                                                 │   │
│   │  Examples: Customer segmentation,               │   │
│   │  Anomaly detection                              │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
│   3️⃣ REINFORCEMENT LEARNING | التعلم التعزيزي         │
│   ┌─────────────────────────────────────────────────┐   │
│   │  Learn through trial and error (rewards)        │   │
│   │  التعلم من خلال التجربة والمكافآت              │   │
│   │                                                 │   │
│   │  Agent ─► Action ─► Environment                 │   │
│   │    ▲                     │                      │   │
│   │    └── Reward/Penalty ◄──┘                      │   │
│   │                                                 │   │
│   │  Examples: Game playing, Self-driving cars,     │   │
│   │  Robot navigation                               │   │
│   └─────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 6. AI Winters and Resurgence | شتاء الذكاء الاصطناعي وانبعاثه

```
┌─────────────────────────────────────────────────────────┐
│              AI WINTERS EXPLAINED                        │
│              شرح شتاء الذكاء الاصطناعي                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   📈 HYPE                                               │
│    │                                                    │
│    │    /\                 /\                          │
│    │   /  \               /  \          📈            │
│    │  /    \     /\      /    \        /              │
│    │ /      \   /  \    /      \      /               │
│    │/        \/    \  /        \    /                 │
│    └────────────────────────────────────── TIME       │
│     1950s  1970s  1980s 1990s  2010s  2020s           │
│                                                          │
│   AI WINTER 1 (1974-1980):                              │
│   • Overpromised results not delivered                  │
│   • Funding cuts from governments                       │
│   • Hardware limitations                                │
│                                                          │
│   AI WINTER 2 (1987-1993):                              │
│   • Expert Systems failed to scale                      │
│   • Desktop computers replaced expensive AI machines    │
│   • Reduced commercial interest                         │
│                                                          │
│   CURRENT AI BOOM (2012-Present):                       │
│   • Deep Learning breakthroughs                         │
│   • Big Data availability                               │
│   • Powerful GPUs                                       │
│   • Cloud computing                                     │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📝 Key Terms | المصطلحات الرئيسية

| English | العربية | Definition |
|---------|---------|------------|
| Artificial Intelligence | الذكاء الاصطناعي | Machine simulation of human intelligence |
| Machine Learning | التعلم الآلي | Systems learning from data |
| Deep Learning | التعلم العميق | Multi-layer neural networks |
| Neural Network | الشبكة العصبية | Computing systems inspired by brain |
| Turing Test | اختبار تورنغ | Test for machine intelligence |
| Narrow AI | الذكاء الضيق | AI for specific tasks |
| General AI | الذكاء العام | Human-level AI (theoretical) |
| NLP | معالجة اللغة الطبيعية | Natural Language Processing |
| Computer Vision | الرؤية الحاسوبية | Image/video understanding |
| Supervised Learning | التعلم بإشراف | Learning with labeled data |

---

## 📖 Review Questions | أسئلة المراجعة

1. Define Artificial Intelligence in your own words.
   عرّف الذكاء الاصطناعي بكلماتك الخاصة.

2. What is the difference between Narrow AI and General AI?
   ما الفرق بين الذكاء الاصطناعي الضيق والذكاء العام؟

3. Who coined the term "Artificial Intelligence" and when?
   من صاغ مصطلح "الذكاء الاصطناعي" ومتى؟

4. Explain the Turing Test and its significance.
   اشرح اختبار تورنغ وأهميته.

5. Name the three types of Machine Learning.
   اذكر الأنواع الثلاثة للتعلم الآلي.

---

## 🔜 Next Week Preview | معاينة الأسبوع القادم

**Week 9**: AI Techniques and Approaches
**الأسبوع 9**: تقنيات ومناهج الذكاء الاصطناعي
