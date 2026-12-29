Last updated: 2026-12-04

# مكتبة versioneer للغة APL

مكتبة versioneer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `versioneer`.

## التثبيت

```
عمار مكتبة تحميل versioneer
```

أو من داخل مشروعك:

```apl
استورد versioneer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `versioneer`، فلازم تكون متسطبة:

```
pip install versioneer
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 34، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيرسيونير_اكتب_إلى_فيرسيون_ملف` | `versioneer.write_to_version_file` | دالة |
| `فيرسيونير_بيب_440_قسّم_بوست` | `versioneer.pep440_split_post` | دالة |
| `فيرسيونير_جلب_إعداد_فروم_روت` | `versioneer.get_config_from_root` | دالة |
| `فيرسيونير_جلب_روت` | `versioneer.get_root` | دالة |
| `فيرسيونير_جلب_فيرسيون` | `versioneer.get_version` | دالة |
| `فيرسيونير_جلب_فيرسيونس` | `versioneer.get_versions` | دالة |
| `فيرسيونير_جلب_كمدكلاس` | `versioneer.get_cmdclass` | دالة |
| `فيرسيونير_جيت_بيسيس_فروم_فكس` | `versioneer.git_pieces_from_vcs` | دالة |
| `فيرسيونير_جيت_جلب_كيوردس` | `versioneer.git_get_keywords` | دالة |
| `فيرسيونير_جيت_فيرسيونس_فروم_كيوردس` | `versioneer.git_versions_from_keywords` | دالة |
| `فيرسيونير_دو_سيتوب` | `versioneer.do_setup` | دالة |
| `فيرسيونير_دو_فكس_ينستال` | `versioneer.do_vcs_install` | دالة |
| `فيرسيونير_ديتيكت_ينستاليد_فيرسيون` | `versioneer.detect_installed_version` | دالة |
| `فيرسيونير_ريجيستير_فكس_هاندلير` | `versioneer.register_vcs_handler` | دالة |
| `فيرسيونير_ريندير` | `versioneer.render` | دالة |
| `فيرسيونير_ريندير_بيب_440` | `versioneer.render_pep440` | دالة |
| `فيرسيونير_ريندير_بيب_440_بر` | `versioneer.render_pep440_pre` | دالة |
| `فيرسيونير_ريندير_بيب_440_برانتش` | `versioneer.render_pep440_branch` | دالة |
| `فيرسيونير_ريندير_بيب_440_بوست` | `versioneer.render_pep440_post` | دالة |
| `فيرسيونير_ريندير_بيب_440_بوست_برانتش` | `versioneer.render_pep440_post_branch` | دالة |
| `فيرسيونير_ريندير_بيب_440_ولد` | `versioneer.render_pep440_old` | دالة |
| `فيرسيونير_ريندير_جيت_ديسكريب` | `versioneer.render_git_describe` | دالة |
| `فيرسيونير_ريندير_جيت_ديسكريب_لونج` | `versioneer.render_git_describe_long` | دالة |
| `فيرسيونير_زائد_ور_دوت` | `versioneer.plus_or_dot` | دالة |
| `فيرسيونير_سكان_سيتوب_بي` | `versioneer.scan_setup_py` | دالة |
| `فيرسيونير_سيتوب_كوماند` | `versioneer.setup_command` | دالة |
| `فيرسيونير_شغّل_كوماند` | `versioneer.run_command` | دالة |
| `فيرسيونير_فيرسيونس_فروم_بارينتدير` | `versioneer.versions_from_parentdir` | دالة |
| `فيرسيونير_فيرسيونس_فروم_ملف` | `versioneer.versions_from_file` | دالة |
| `فيرسيونير_فيرسيونير_إعداد` | `versioneer.VersioneerConfig` | دالة |
| `فيرسيونير_فيرسيونير_باد_روت_خطأ` | `versioneer.VersioneerBadRootError` | دالة |
| `فيرسيونير_فيندور` | `versioneer.vendor` | دالة |
| `فيرسيونير_مين` | `versioneer.main` | دالة |
| `فيرسيونير_نوت_ثيس_ميثود` | `versioneer.NotThisMethod` | دالة |
| `فيرسيونير_INIT_PY_سنيبيت` | `versioneer.INIT_PY_SNIPPET` | ثابت |
| `فيرسيونير_OLD_سنيبيت` | `versioneer.OLD_SNIPPET` | ثابت |
| `فيرسيونير_SHORT_فيرسيون_PY` | `versioneer.SHORT_VERSION_PY` | ثابت |
| `فيرسيونير_إعداد_ERROR` | `versioneer.CONFIG_ERROR` | ثابت |
| `فيرسيونير_عينة_إعداد` | `versioneer.SAMPLE_CONFIG` | ثابت |
| `فيرسيونير_فيرسيونير` | `versioneer.VERSIONEER` | ثابت |
| `فيرسيونير_فيرسيونير_بيب518` | `versioneer.VERSIONEER_PEP518` | ثابت |
