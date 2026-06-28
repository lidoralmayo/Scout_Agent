# ⚽ Football Scout Multi-Agent System

ברוכים הבאים למערכת **Football Scout Multi-Agent System** – מערכת סקאוטינג חכמה המבוססת על ארכיטקטורת Multi-Agent, שנועדה לאתר, לסנן ולהעריך שחקני כדורגל מתוך מאגר הנתונים המקומי `kl.csv` (נתוני FIFA).

המערכת היא צוות הנהלה מקצועי של מועדון כדורגל, המקבל בקשות בשפה טבעית מבעלי הקבוצה ומפיק דוח סקאוטינג מדויק, אמין ומעוצב.

---

# ✨ תכונות מרכזיות

## 🧠 ארכיטקטורת Multi-Agent

המערכת מחלקת את העבודה בין מספר סוכנים ייעודיים:

- 🕵️‍♂️ Scout Agent – אחראי על איתור וסינון שחקנים.
- 💼 Finance Manager – בודק התאמה לתקציב ומציג נתונים פיננסיים.
- 👔 Sporting Director – בונה ומציג את דוח הסקאוטינג הסופי.

---

## 📊 עיבוד נתונים אמין

המערכת:

- קוראת קבצי CSV מורכבים.
- מתמודדת עם בעיות קידוד ותווים מיוחדים.
- מנקה שמות עמודות עם רווחים ותווים נסתרים.
- ממירה ערכים כספיים כגון:
  - `€110.5M`
  - `€500K`
  - `€1.2B`

  לערכים מספריים מדויקים לצורך חישובים.

### Strictly No Hallucinations

המערכת אינה ממציאה נתונים.

אם מידע מסוים חסר בקובץ הנתונים (למשל Release Clause), יוצג:

```text
N/A
```

במקום ערך מומצא.

---

## 💬 ממשק משתמש מודרני

ממשק צ'אט רספונסיבי בדפדפן המאפשר לבצע חיפושים בשפה טבעית.

דוגמאות:

```text
I'm looking for a fast winger with a budget of $50M
```

```text
Find me a striker with a $500K budget
```

```text
I need a defensive midfielder under $15M
```

---

## 🔒 עבודה מקומית בלבד

המערכת פועלת באופן מקומי ואינה דורשת API חיצוני לצורך גישה למאגר השחקנים.

כל הנתונים נשלפים ישירות מקובץ:

```text
kl.csv
```

---

# 🧠 ארכיטקטורת הסוכנים

## 🕵️‍♂️ Scout Agent (`scout_agent.py`)

### תפקיד

ה"עיניים על המגרש".

### אחריות

- קריאת קובץ CSV.
- טיפול בבעיות קידוד.
- ניקוי שמות עמודות.
- המרת מחירים ושכר לערכים מספריים.
- חיפוש לפי:
  - עמדה
  - שם שחקן
  - סגנון משחק
- דירוג ומיון השחקנים לפי Overall Rating.

### פלט

רשימה רחבה של מועמדים פוטנציאליים.

---

## 💼 Finance Manager (`finance_manager.py`)

### תפקיד

"שומר על הקופה".

### אחריות

- קבלת רשימת השחקנים מהסקאוט.
- השוואת שווי שוק לתקציב שהוגדר.
- סינון שחקנים שאינם עומדים בתקציב.
- הצגת נתונים פיננסיים:

  - Market Value
  - Wage
  - Release Clause

### חשוב

אם Release Clause אינו קיים:

```text
N/A
```

יוצג במקום ערך משוער.

---

## 👔 Sporting Director (`sporting_director.py`)

### תפקיד

"הפרזנטור".

### אחריות

- קבלת הרשימה המסוננת ממנהל הכספים.
- בניית דוח מקצועי.
- הוספת הערות התאמה טקטית.
- עיצוב הפלט להצגה בממשק המשתמש.

### פלט

דוח סקאוטינג מסודר וקריא.

---

# 🔄 זרימת העבודה במערכת

```text
User
  ↓
football_chat_ui.html
  ↓
app.py
  ↓
main.py
  ↓
Scout Agent
  ↓
Finance Manager
  ↓
Sporting Director
  ↓
Final Report
```

## תהליך מלא

### 1️⃣ המשתמש

מקליד בקשה בצ'אט.

לדוגמה:

```text
I'm looking for a winger with a fast and technical profile and a budget of $100M
```

---

### 2️⃣ Front-End

הממשק:

- מזהה עמדה
- מזהה תקציב
- מזהה פרופיל משחק

ושולח בקשת POST לשרת.

---

### 3️⃣ Server (`app.py`)

מקבל את הבקשה ומעביר אותה ל-Orchestrator.

---

### 4️⃣ Orchestrator (`main.py`)

מפעיל את שרשרת הסוכנים:

```text
Scout Agent
     ↓
Finance Manager
     ↓
Sporting Director
```

---

### 5️⃣ החזרת התוצאה

הדוח הסופי מוצג למשתמש בטבלה רספונסיבית בממשק הצ'אט.

---

# 📁 מבנה הפרויקט

```text
project/
│
├── app.py
├── main.py
├── scout_agent.py
├── finance_manager.py
├── sporting_director.py
├── football_chat_ui.html
├── kl.csv
├── requirements.txt
├── .env
└── README.md
```

### פירוט הקבצים

| קובץ | תיאור |
|--------|--------|
| `app.py` | שרת HTTP מקומי |
| `main.py` | Orchestrator המנהל את הסוכנים |
| `scout_agent.py` | סוכן הסקאוטינג |
| `finance_manager.py` | סוכן התקציב והכספים |
| `sporting_director.py` | בניית הדוח הסופי |
| `football_chat_ui.html` | ממשק המשתמש |
| `kl.csv` | מסד הנתונים |
| `requirements.txt` | תלויות הפרויקט |
| `.env` | הגדרות סביבה (אופציונלי) |

---

# 🚀 התקנה והפעלה

## שלב 1: יצירת Virtual Environment

בתיקיית הפרויקט הרץ:

```bash
python -m venv .venv
```

---

## שלב 2: הפעלת הסביבה הווירטואלית

יש להפעיל את הסביבה בכל פתיחת טרמינל חדש.

### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

אם מתקבלת שגיאת הרשאות:

```powershell
Set-ExecutionPolicy Unrestricted -Scope CurrentUser
```

ולאחר מכן:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

### Mac / Linux

```bash
source .venv/bin/activate
```

כאשר הסביבה פעילה תופיע בתחילת השורה:

```text
(.venv)
```

---

---
PS E:\PROJECT> python -m venv .venv        
PS E:\PROJECT> .\.venv\Scripts\Activate.ps1
(.venv) PS E:\PROJECT>  python ./app.py   
---



## שלב 3: התקנת תלויות

```bash
pip install -r requirements.txt
```

---

## שלב 4: הרצת השרת

ודא שקובץ:

```text
kl.csv
```

נמצא בתיקיית הפרויקט הראשית.

לאחר מכן הרץ:

```bash
python app.py
//or  
python ./app.py
```

---

## שלב 5: פתיחת המערכת

פתח בדפדפן:

```text
http://localhost:8000/football_chat_ui.html
```

---

# 💡 איך משתמשים במערכת

פשוט כתוב באנגלית את סוג השחקן שאתה מחפש.

---

## הערה חשובה

אם חיפשת שחקן מסוים או פרופיל מסוים ולא התקבלו תוצאות:

ייתכן שהתקציב שהוגדר נמוך משווי השוק של השחקן בקובץ הנתונים.

במקרה כזה:

✅ הגדל את התקציב ונסה שוב.

---

# 🎯 מטרת הפרויקט

הפרויקט מדגים כיצד ניתן לבנות מערכת Multi-Agent מלאה המשלבת:

- Data Processing
- Data Cleaning
- Budget Analysis
- Football Scouting
- Natural Language Search
- Local Web Interface

וכל זאת תוך שמירה על:

- אמינות נתונים
- שקיפות
- ללא המצאת מידע
- ארכיטקטורה מודולרית וקלה להרחבה

---

**Built with ❤️ for Football Analytics & Multi-Agent Systems**