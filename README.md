Last updated: 2026-12-18

# مكتبة pysigscan للغة APL

مكتبة pysigscan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pysigscan`.

## التثبيت

```
عمار مكتبة تحميل pysigscan
```

أو من داخل مشروعك:

```apl
استورد pysigscan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pysigscan`، فلازم تكون متسطبة:

```
pip install libsigscan-python
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 18، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_سيج_سكان_جلب_فيرسيون` | `pysigscan.get_version` | دالة |
| `باي_سيج_سكان_سكان_حالة` | `pysigscan.scan_state` | دالة |
| `باي_سيج_سكان_سكان_حالة_جلب_رقم_من_سكان_ريسولتس` | `pysigscan.scan_state.get_number_of_scan_results` | دالة |
| `باي_سيج_سكان_سكان_حالة_جلب_سكان_نتيجة` | `pysigscan.scan_state.get_scan_result` | دالة |
| `باي_سيج_سكان_سكان_حالة_ضبط_بيانات_حجم` | `pysigscan.scan_state.set_data_size` | دالة |
| `باي_سيج_سكان_سكان_ريسولتس` | `pysigscan.scan_results` | دالة |
| `باي_سيج_سكان_سكان_نتيجة` | `pysigscan.scan_result` | دالة |
| `باي_سيج_سكان_سكان_نتيجة_جلب_يدينتيفير` | `pysigscan.scan_result.get_identifier` | دالة |
| `باي_سيج_سكان_سكانير` | `pysigscan.scanner` | دالة |
| `باي_سيج_سكان_سكانير_أضف_سيجناتور` | `pysigscan.scanner.add_signature` | دالة |
| `باي_سيج_سكان_سكانير_سكان_إيقاف` | `pysigscan.scanner.scan_stop` | دالة |
| `باي_سيج_سكان_سكانير_سكان_بدء` | `pysigscan.scanner.scan_start` | دالة |
| `باي_سيج_سكان_سكانير_سكان_بوفير` | `pysigscan.scanner.scan_buffer` | دالة |
| `باي_سيج_سكان_سكانير_سكان_ملف` | `pysigscan.scanner.scan_file` | دالة |
| `باي_سيج_سكان_سكانير_سكان_ملف_وبجيكت` | `pysigscan.scanner.scan_file_object` | دالة |
| `باي_سيج_سكان_سكانير_سيجنال_ابورت` | `pysigscan.scanner.signal_abort` | دالة |
| `باي_سيج_سكان_سكانير_ضبط_سكان_بوفير_حجم` | `pysigscan.scanner.set_scan_buffer_size` | دالة |
| `باي_سيج_سكان_سيجناتور_أعلام` | `pysigscan.signature_flags` | دالة |
| `باي_سيج_سكان_سيجناتور_أعلام_NO_وفسيت` | `pysigscan.signature_flags.NO_OFFSET` | ثابت |
| `باي_سيج_سكان_سيجناتور_أعلام_ريلاتيف_FROM_END` | `pysigscan.signature_flags.RELATIVE_FROM_END` | ثابت |
| `باي_سيج_سكان_سيجناتور_أعلام_ريلاتيف_FROM_START` | `pysigscan.signature_flags.RELATIVE_FROM_START` | ثابت |
| `باي_سيج_سكان_سيجناتور_أعلام_وفسيت_ريلاتيف_FROM_END` | `pysigscan.signature_flags.OFFSET_RELATIVE_FROM_END` | ثابت |
| `باي_سيج_سكان_سيجناتور_أعلام_وفسيت_ريلاتيف_FROM_START` | `pysigscan.signature_flags.OFFSET_RELATIVE_FROM_START` | ثابت |
