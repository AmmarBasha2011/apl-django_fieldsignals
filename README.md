# مكتبة django_fieldsignals للغة APL

مكتبة fieldsignals للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fieldsignals`.

## التثبيت

```
عمار مكتبة تحميل django_fieldsignals
```

أو من داخل مشروعك:

```apl
استورد fieldsignals
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fieldsignals`، فلازم تكون متسطبة:

```
pip install django-fieldsignals
```

## الكلمات اللي بتضيفها

**9 عنصراً عربياً** (الدوال: 8، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيلدسيجنالس_سيجنالس_بر_ساف_تشانجيد_سيجنال` | `fieldsignals.signals.PreSaveChangedSignal` | دالة |
| `فيلدسيجنالس_سيجنالس_بر_ساف_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس` | `fieldsignals.signals.PreSaveChangedSignal.connect_source_signals` | دالة |
| `فيلدسيجنالس_سيجنالس_بوست_ساف_تشانجيد_سيجنال` | `fieldsignals.signals.PostSaveChangedSignal` | دالة |
| `فيلدسيجنالس_سيجنالس_بوست_ساف_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس` | `fieldsignals.signals.PostSaveChangedSignal.connect_source_signals` | دالة |
| `فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال` | `fieldsignals.signals.ChangedSignal` | دالة |
| `فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_جلب_اند_حدّث_تشانجيد_فيلدس` | `fieldsignals.signals.ChangedSignal.get_and_update_changed_fields` | دالة |
| `فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_كونيكت` | `fieldsignals.signals.ChangedSignal.connect` | دالة |
| `فيلدسيجنالس_سيجنالس_تشانجيد_سيجنال_كونيكت_ساورك_سيجنالس` | `fieldsignals.signals.ChangedSignal.connect_source_signals` | دالة |
| `فيلدسيجنالس_سيجنالس_TYPE_تشيكينج` | `fieldsignals.signals.TYPE_CHECKING` | ثابت |
