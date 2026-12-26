# אמיתי לוי אקדמיה · ללמוד וללמד

אתר אחד, שלוש תוכניות. מתחילים מ־[PROJECT.md](PROJECT.md) ומ־[STATUS.md](STATUS.md).

| תיקייה | מה יש בה |
|---|---|
| `public/` | האתר (עברית). `public/lessons/1…12/` = עמוד לכל שיעור עם המערך המלא |
| `scripts/course.py` | התוכן של השיעורים. אחרי שינוי: `python3 scripts/build-lessons.py` |
| `docs/` | הסילבוס כטקסט, ומסמך תכנון ישן (ארכיון) |
| `marketing/marketing.md` | טיוטות לשלוש התוכניות |
| `marketing/make.py` | בונה את כל התמונות: `public/og*.png`, `public/flyer.png` ותמונה לכל קהל |
| `college/` | הבנייה של הקורסים הדיגיטליים |

## העלאה לאוויר (Firebase Hosting)

```
firebase deploy --only hosting --project <PROJECT_ID>
```
