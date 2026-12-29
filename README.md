Last updated: 2026-12-08

# مكتبة gupt_mcp للغة APL

مكتبة gupt_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gupt_mcp`.

## التثبيت

```
عمار مكتبة تحميل gupt_mcp
```

أو من داخل مشروعك:

```apl
استورد gupt_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gupt_mcp`، فلازم تكون متسطبة:

```
pip install gupt-mcp
```

## الكلمات اللي بتضيفها

**156 عنصراً عربياً** (الدوال: 141، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جوبت_مكب_أنواع_ديتيكتيون_نتيجة` | `gupt_mcp.types.DetectionResult` | دالة |
| `جوبت_مكب_أنواع_ريبلاسيمينت` | `gupt_mcp.types.Replacement` | دالة |
| `جوبت_مكب_أنواع_ريداكتيون_نتيجة` | `gupt_mcp.types.RedactionResult` | دالة |
| `جوبت_مكب_أنواع_ينتيتي` | `gupt_mcp.types.Entity` | دالة |
| `جوبت_مكب_إعداد_إعداد` | `gupt_mcp.config.Config` | دالة |
| `جوبت_مكب_إعداد_إعداد_حمّل` | `gupt_mcp.config.Config.load` | دالة |
| `جوبت_مكب_إعداد_إعداد_فروم_مابينج` | `gupt_mcp.config.Config.from_mapping` | دالة |
| `جوبت_مكب_اب_بويلد_ينجين` | `gupt_mcp.app.build_engine` | دالة |
| `جوبت_مكب_اب_جوبت` | `gupt_mcp.app.Gupt` | دالة |
| `جوبت_مكب_اب_جوبت_بوليسيس` | `gupt_mcp.app.Gupt.policies` | دالة |
| `جوبت_مكب_اب_جوبت_ريداكت` | `gupt_mcp.app.Gupt.redact` | دالة |
| `جوبت_مكب_اب_جوبت_ريداكت_جسون` | `gupt_mcp.app.Gupt.redact_json` | دالة |
| `جوبت_مكب_اب_جوبت_ريداكت_ملف` | `gupt_mcp.app.Gupt.redact_file` | دالة |
| `جوبت_مكب_اب_جوبت_ريستور` | `gupt_mcp.app.Gupt.restore` | دالة |
| `جوبت_مكب_اب_جوبت_ريستور_جسون` | `gupt_mcp.app.Gupt.restore_json` | دالة |
| `جوبت_مكب_اب_جوبت_ريستور_ملف` | `gupt_mcp.app.Gupt.restore_file` | دالة |
| `جوبت_مكب_اب_جوبت_سكان` | `gupt_mcp.app.Gupt.scan` | دالة |
| `جوبت_مكب_اب_جوبت_سكان_مسار` | `gupt_mcp.app.Gupt.scan_path` | دالة |
| `جوبت_مكب_اب_جوبت_فورجيت` | `gupt_mcp.app.Gupt.forget` | دالة |
| `جوبت_مكب_اب_جوبت_معلومات` | `gupt_mcp.app.Gupt.info` | دالة |
| `جوبت_مكب_اب_جوبت_ينتيتيس` | `gupt_mcp.app.Gupt.entities` | دالة |
| `جوبت_مكب_اب_فروم_ينف` | `gupt_mcp.app.from_env` | دالة |
| `جوبت_مكب_اوديت_ماك_سينك` | `gupt_mcp.audit.make_sink` | دالة |
| `جوبت_مكب_بوليسيس_الوس` | `gupt_mcp.policies.allows` | دالة |
| `جوبت_مكب_بوليسيس_ريسولف_بوليسي` | `gupt_mcp.policies.resolve_policy` | دالة |
| `جوبت_مكب_تشيكسومس_ابا_راوتينج_هل_فاليد` | `gupt_mcp.checksums.aba_routing_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_ادهار_هل_فاليد` | `gupt_mcp.checksums.aadhaar_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_اوستراليا_ابن_هل_فاليد` | `gupt_mcp.checksums.australia_abn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_اوستراليا_تفن_هل_فاليد` | `gupt_mcp.checksums.australia_tfn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_اوستراليا_ميديكار_هل_فاليد` | `gupt_mcp.checksums.australia_medicare_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_برازيل_كبف_هل_فاليد` | `gupt_mcp.checksums.brazil_cpf_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_برازيل_كنبج_هل_فاليد` | `gupt_mcp.checksums.brazil_cnpj_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_بورتوجال_نيف_هل_فاليد` | `gupt_mcp.checksums.portugal_nif_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_بولاند_بيسيل_هل_فاليد` | `gupt_mcp.checksums.poland_pesel_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_بيتكوين_ادريس_هل_فاليد` | `gupt_mcp.checksums.bitcoin_address_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_بيلجيوم_نرن_هل_فاليد` | `gupt_mcp.checksums.belgium_nrn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_تشينا_ريسيدينت_يد_هل_فاليد` | `gupt_mcp.checksums.china_resident_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_توركي_تكن_هل_فاليد` | `gupt_mcp.checksums.turkey_tckn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_ثيلاند_يد_هل_فاليد` | `gupt_mcp.checksums.thailand_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_جابان_مي_رقم_هل_فاليد` | `gupt_mcp.checksums.japan_my_number_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_جستين_تشيك_حرف` | `gupt_mcp.checksums.gstin_check_char` | دالة |
| `جوبت_مكب_تشيكسومس_جستين_هل_فاليد` | `gupt_mcp.checksums.gstin_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_جيرماني_تاكس_يد_هل_فاليد` | `gupt_mcp.checksums.germany_tax_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_دي_هل_فاليد` | `gupt_mcp.checksums.dea_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_ساوث_افريكا_يد_هل_فاليد` | `gupt_mcp.checksums.south_africa_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_ساودي_يد_هل_فاليد` | `gupt_mcp.checksums.saudi_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_سبين_دني_هل_فاليد` | `gupt_mcp.checksums.spain_dni_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_سويدين_بيرسونومير_هل_فاليد` | `gupt_mcp.checksums.sweden_personnummer_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_سينجابور_نريك_هل_فاليد` | `gupt_mcp.checksums.singapore_nric_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_فرانك_نير_هل_فاليد` | `gupt_mcp.checksums.france_nir_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_فيرهويف_تشيك_ديجيت` | `gupt_mcp.checksums.verhoeff_check_digit` | دالة |
| `جوبت_مكب_تشيكسومس_فيرهويف_هل_فاليد` | `gupt_mcp.checksums.verhoeff_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_فين_هل_فاليد` | `gupt_mcp.checksums.vin_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_فينلاند_هيتو_هل_فاليد` | `gupt_mcp.checksums.finland_hetu_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_كريديت_كارد_هل_فاليد` | `gupt_mcp.checksums.credit_card_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_لوهن_تشيك_ديجيت` | `gupt_mcp.checksums.luhn_check_digit` | دالة |
| `جوبت_مكب_تشيكسومس_لوهن_مجموع` | `gupt_mcp.checksums.luhn_sum` | دالة |
| `جوبت_مكب_تشيكسومس_لوهن_هل_فاليد` | `gupt_mcp.checksums.luhn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_مود_97_هل_فاليد` | `gupt_mcp.checksums.mod97_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_نبي_هل_فاليد` | `gupt_mcp.checksums.npi_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_نز_يرد_هل_فاليد` | `gupt_mcp.checksums.nz_ird_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_نيثيرلاندس_بسن_هل_فاليد` | `gupt_mcp.checksums.netherlands_bsn_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_هونج_كونج_يد_هل_فاليد` | `gupt_mcp.checksums.hong_kong_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_واي_يميراتيس_يد_هل_فاليد` | `gupt_mcp.checksums.uae_emirates_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_وك_نهس_هل_فاليد` | `gupt_mcp.checksums.uk_nhs_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_يبان_هل_فاليد` | `gupt_mcp.checksums.iban_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_يتالي_فيسكال_كود_هل_فاليد` | `gupt_mcp.checksums.italy_fiscal_code_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_يسرايل_يد_هل_فاليد` | `gupt_mcp.checksums.israel_id_is_valid` | دالة |
| `جوبت_مكب_تشيكسومس_يمي_هل_فاليد` | `gupt_mcp.checksums.imei_is_valid` | دالة |
| `جوبت_مكب_ريداكتور_ريداكتور` | `gupt_mcp.redactor.Redactor` | دالة |
| `جوبت_مكب_ريداكتور_ريداكتور_ريداكت` | `gupt_mcp.redactor.Redactor.redact` | دالة |
| `جوبت_مكب_ريداكتور_ريداكتور_ريستور` | `gupt_mcp.redactor.Redactor.restore` | دالة |
| `جوبت_مكب_ريداكتور_ريداكتور_سكان` | `gupt_mcp.redactor.Redactor.scan` | دالة |
| `جوبت_مكب_ريداكتور_ريداكتور_ينتيتيس_فور` | `gupt_mcp.redactor.Redactor.entities_for` | دالة |
| `جوبت_مكب_ريداكتور_سيتينجس` | `gupt_mcp.redactor.Settings` | دالة |
| `جوبت_مكب_ريداكتور_ميرج_سبانس` | `gupt_mcp.redactor.merge_spans` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_أساس_رول` | `gupt_mcp.recognizers.base.Rule` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_أساس_رول_فروم_إعداد` | `gupt_mcp.recognizers.base.rule_from_config` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول` | `gupt_mcp.recognizers.base.CompiledRule` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول_بويلد` | `gupt_mcp.recognizers.base.CompiledRule.build` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول_سكور_عند` | `gupt_mcp.recognizers.base.CompiledRule.score_at` | دالة |
| `جوبت_مكب_ريكوجنيزيرس_سيكريتس_لوكس_ليك_ريل_سيكريت` | `gupt_mcp.recognizers.secrets.looks_like_real_secret` | دالة |
| `جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور` | `gupt_mcp.structured.StructuredRedactor` | دالة |
| `جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريداكت_جسون` | `gupt_mcp.structured.StructuredRedactor.redact_json` | دالة |
| `جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريداكت_كسف` | `gupt_mcp.structured.StructuredRedactor.redact_csv` | دالة |
| `جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريستور_جسون` | `gupt_mcp.structured.StructuredRedactor.restore_json` | دالة |
| `جوبت_مكب_ستروكتوريد_ستروكتوريد_نتيجة` | `gupt_mcp.structured.StructuredResult` | دالة |
| `جوبت_مكب_ستروكتوريد_فيلد_هينتس` | `gupt_mcp.structured.FieldHints` | دالة |
| `جوبت_مكب_ستروكتوريد_فيلد_هينتس_بويلد` | `gupt_mcp.structured.FieldHints.build` | دالة |
| `جوبت_مكب_ستروكتوريد_فيلد_هينتس_ينتيتي_فور` | `gupt_mcp.structured.FieldHints.entity_for` | دالة |
| `جوبت_مكب_سيرفير_إنشاء_سيرفير` | `gupt_mcp.server.create_server` | دالة |
| `جوبت_مكب_سيرفير_مين` | `gupt_mcp.server.main` | دالة |
| `جوبت_مكب_فاولت_سيسيون` | `gupt_mcp.vault.Session` | دالة |
| `جوبت_مكب_فاولت_فاولت` | `gupt_mcp.vault.Vault` | دالة |
| `جوبت_مكب_فاولت_فاولت_إحصاءات` | `gupt_mcp.vault.Vault.stats` | دالة |
| `جوبت_مكب_فاولت_فاولت_افتح` | `gupt_mcp.vault.Vault.open` | دالة |
| `جوبت_مكب_فاولت_فاولت_جلب` | `gupt_mcp.vault.Vault.get` | دالة |
| `جوبت_مكب_فاولت_فاولت_فورجيت` | `gupt_mcp.vault.Vault.forget` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس` | `gupt_mcp.files.FileSandbox` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس_اقرأ_نص` | `gupt_mcp.files.FileSandbox.read_text` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس_اكتب_نص` | `gupt_mcp.files.FileSandbox.write_text` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس_ريسولف` | `gupt_mcp.files.FileSandbox.resolve` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس_فروم_ديرس` | `gupt_mcp.files.FileSandbox.from_dirs` | دالة |
| `جوبت_مكب_فيليس_ملف_ساندبوكس_والك` | `gupt_mcp.files.FileSandbox.walk` | دالة |
| `جوبت_مكب_كلي_بويلد_بارسير` | `gupt_mcp.cli.build_parser` | دالة |
| `جوبت_مكب_كلي_كمد_بوليسيس` | `gupt_mcp.cli.cmd_policies` | دالة |
| `جوبت_مكب_كلي_كمد_ريداكت` | `gupt_mcp.cli.cmd_redact` | دالة |
| `جوبت_مكب_كلي_كمد_ريستور` | `gupt_mcp.cli.cmd_restore` | دالة |
| `جوبت_مكب_كلي_كمد_سكان` | `gupt_mcp.cli.cmd_scan` | دالة |
| `جوبت_مكب_كلي_كمد_سيرف` | `gupt_mcp.cli.cmd_serve` | دالة |
| `جوبت_مكب_كلي_كمد_ينتيتيس` | `gupt_mcp.cli.cmd_entities` | دالة |
| `جوبت_مكب_كلي_مين` | `gupt_mcp.cli.main` | دالة |
| `جوبت_مكب_وبيراتورس_توكين_بوك` | `gupt_mcp.operators.TokenBook` | دالة |
| `جوبت_مكب_وبيراتورس_توكين_بوك_التالي_فهرس` | `gupt_mcp.operators.TokenBook.next_index` | دالة |
| `جوبت_مكب_وبيراتورس_توكين_بوك_ريكورد` | `gupt_mcp.operators.TokenBook.record` | دالة |
| `جوبت_مكب_وبيراتورس_توكين_بوك_لوكوب` | `gupt_mcp.operators.TokenBook.lookup` | دالة |
| `جوبت_مكب_وبيراتورس_ريبلاسير` | `gupt_mcp.operators.Replacer` | دالة |
| `جوبت_مكب_وبيراتورس_ريبلاسير_ريبلاك` | `gupt_mcp.operators.Replacer.replace` | دالة |
| `جوبت_مكب_وبيراتورس_سينثيسيز` | `gupt_mcp.operators.synthesize` | دالة |
| `جوبت_مكب_وبيراتورس_فاليدات_تيمبلات` | `gupt_mcp.operators.validate_template` | دالة |
| `جوبت_مكب_وبيراتورس_ماسك_قيمة` | `gupt_mcp.operators.mask_value` | دالة |
| `جوبت_مكب_يرورس_اكسيس_دينيد_خطأ` | `gupt_mcp.errors.AccessDeniedError` | دالة |
| `جوبت_مكب_يرورس_جوبت_خطأ` | `gupt_mcp.errors.GuptError` | دالة |
| `جوبت_مكب_يرورس_ديتيكتيون_خطأ` | `gupt_mcp.errors.DetectionError` | دالة |
| `جوبت_مكب_يرورس_ريستور_خطأ` | `gupt_mcp.errors.RestoreError` | دالة |
| `جوبت_مكب_يرورس_سيسيون_نوت_فاوند_خطأ` | `gupt_mcp.errors.SessionNotFoundError` | دالة |
| `جوبت_مكب_يرورس_لو_كونفيدينك_خطأ` | `gupt_mcp.errors.LowConfidenceError` | دالة |
| `جوبت_مكب_يرورس_ونكنون_بوليسي_خطأ` | `gupt_mcp.errors.UnknownPolicyError` | دالة |
| `جوبت_مكب_يرورس_ينبوت_تو_لارج_خطأ` | `gupt_mcp.errors.InputTooLargeError` | دالة |
| `جوبت_مكب_يرورس_ينفاليد_ينبوت_خطأ` | `gupt_mcp.errors.InvalidInputError` | دالة |
| `جوبت_مكب_ينتيتيس_حسب_ريجيون` | `gupt_mcp.entities.by_region` | دالة |
| `جوبت_مكب_ينتيتيس_حسب_كاتيجوري` | `gupt_mcp.entities.by_category` | دالة |
| `جوبت_مكب_ينتيتيس_ينتيتي_معلومات` | `gupt_mcp.entities.EntityInfo` | دالة |
| `جوبت_مكب_ينجين_باتيرن_ينجين` | `gupt_mcp.engine.PatternEngine` | دالة |
| `جوبت_مكب_ينجين_باتيرن_ينجين_ديتيكت` | `gupt_mcp.engine.PatternEngine.detect` | دالة |
| `جوبت_مكب_ينجين_سباسي_نير_ينجين` | `gupt_mcp.engine.SpacyNerEngine` | دالة |
| `جوبت_مكب_ينجين_سباسي_نير_ينجين_ديتيكت` | `gupt_mcp.engine.SpacyNerEngine.detect` | دالة |
| `جوبت_مكب_ينجين_ستاكيد_ينجين` | `gupt_mcp.engine.StackedEngine` | دالة |
| `جوبت_مكب_ينجين_ستاكيد_ينجين_ديتيكت` | `gupt_mcp.engine.StackedEngine.detect` | دالة |
| `جوبت_مكب_ينجين_ينجين` | `gupt_mcp.engine.Engine` | دالة |
| `جوبت_مكب_ينجين_ينجين_ديتيكت` | `gupt_mcp.engine.Engine.detect` | دالة |
| `جوبت_مكب_اب_افتراضي_ريتورن_CHARS` | `gupt_mcp.app.DEFAULT_RETURN_CHARS` | ثابت |
| `جوبت_مكب_بوليسيس_ويلدكارد` | `gupt_mcp.policies.WILDCARD` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_أساس_ID_TOKEN` | `gupt_mcp.recognizers.base.ID_TOKEN` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_أساس_كونتيكست_BONUS` | `gupt_mcp.recognizers.base.CONTEXT_BONUS` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_أساس_كونتيكست_MIN` | `gupt_mcp.recognizers.base.CONTEXT_MIN` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_أساس_نافذة_AFTER` | `gupt_mcp.recognizers.base.WINDOW_AFTER` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_أساس_نافذة_قبل` | `gupt_mcp.recognizers.base.WINDOW_BEFORE` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_كور_DATE` | `gupt_mcp.recognizers.core.DATE` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_كور_ID_TOKEN` | `gupt_mcp.recognizers.core.ID_TOKEN` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_هيلثكار_ID_TOKEN` | `gupt_mcp.recognizers.healthcare.ID_TOKEN` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_ينتيرناتيونال_ID_TOKEN` | `gupt_mcp.recognizers.international.ID_TOKEN` | ثابت |
| `جوبت_مكب_ريكوجنيزيرس_ينديا_ID_TOKEN` | `gupt_mcp.recognizers.india.ID_TOKEN` | ثابت |
| `جوبت_مكب_ستروكتوريد_HINT_SCORE` | `gupt_mcp.structured.HINT_SCORE` | ثابت |
| `جوبت_مكب_سيرفير_ينستروكتيونس` | `gupt_mcp.server.INSTRUCTIONS` | ثابت |
| `جوبت_مكب_وبيراتورس_افتراضي_تيمبلات` | `gupt_mcp.operators.DEFAULT_TEMPLATE` | ثابت |
