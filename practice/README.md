# Software testing concepts — traceability and release readiness

## English

**Course:** MaharaTech: Introduction to Software Testing Concepts & Techniques (completed 29 December 2026).

**What was built:** A small test-management core: test cases tied to requirements, a severity model for defects, a traceability matrix with coverage percentage, and a release-readiness gate that fails while any case is untested or failed, or any blocker is open.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 6 unit tests: traceability, duplicate ids, invalid severity, untested suite, clean release, blocker blocks release. All passing.

## العربية

**الكورس:** MaharaTech: Introduction to Software Testing Concepts & Techniques (خلص ٢٩ ديسمبر ٢٠٢٦).

**اللي اتبني:** نواة إدارة اختبارات: حالات اختبار مربوطة بالمتطلبات، موديل خطورة للعيوب، مصفوفة تتبّع بنسبة تغطية، وبوابة جاهزية للإصدار بترفض طالما فيه حالة مش متجربة أو فاشلة أو عيب blocker مفتوح.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٦ اختبارات: التتبّع، تكرار المعرّفات، خطورة غلط، سويت مش متجربة، إصدار نضيف، ومنع الإصدار بسبب blocker. كلها ناجحة.
