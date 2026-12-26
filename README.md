# אמיתי לוי | ללמוד וללמד — אקדמיה למקצועות העתיד

אתר האקדמיה, הסילבוס והחומרים השיווקיים.

| תיקייה | מה יש בה |
|---|---|
| `public/` | האתר (עברית). `public/lessons/1…12/` = עמוד לכל שיעור עם המערך המלא |
| `scripts/course.py` | התוכן של השיעורים. אחרי שינוי: `python3 scripts/build-lessons.py` |
| `docs/syllabus.md` | סילבוס, 3 סוגי כיתות, מסלול מורים, לוח שבועי |
| `marketing/marketing.md` | פוסטים, וואטסאפ, מייל למנהלים, רעיונות לסרטונים |
| `marketing/make.py` | בונה את כל התמונות: `public/og*.png`, `public/flyer.png` ותמונה לכל קהל |
| `college/` | הבנייה של הקורסים הדיגיטליים |

## העלאה לאוויר (Firebase Hosting)

```
firebase deploy --only hosting --project <PROJECT_ID>
```
