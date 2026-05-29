# البدء السريع

تراث هو نموذج محلي تجريبي لرقمنة المخطوطات مع مراعاة الحقوق والمصدر والمراجعة البشرية.

تشغيل الاختبارات:

```powershell
python -m unittest discover -s tests -v
```

تشغيل واجهة API:

```powershell
$env:PYTHONPATH="services/catalog-api"; python -m turath_catalog.server
```

افتح `apps/workbench/index.html` لمشاهدة الواجهة ثنائية اللغة.

تنبيه: البيانات تركيبية فقط، ولا يجوز استخدام هذا النموذج مع مخطوطات حقيقية أو مواد مقيدة الحقوق.
