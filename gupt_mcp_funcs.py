"""مولّد تلقائياً — مكتبة gupt_mcp لـ APL.

مكتبة gupt_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gupt_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GUPT_MCP_FUNCS = {
    "جوبت_مكب_أنواع_ديتيكتيون_نتيجة": "gupt_mcp.types.DetectionResult",
    "جوبت_مكب_أنواع_ريبلاسيمينت": "gupt_mcp.types.Replacement",
    "جوبت_مكب_أنواع_ريداكتيون_نتيجة": "gupt_mcp.types.RedactionResult",
    "جوبت_مكب_أنواع_ينتيتي": "gupt_mcp.types.Entity",
    "جوبت_مكب_إعداد_إعداد": "gupt_mcp.config.Config",
    "جوبت_مكب_إعداد_إعداد_حمّل": "gupt_mcp.config.Config.load",
    "جوبت_مكب_إعداد_إعداد_فروم_مابينج": "gupt_mcp.config.Config.from_mapping",
    "جوبت_مكب_اب_بويلد_ينجين": "gupt_mcp.app.build_engine",
    "جوبت_مكب_اب_جوبت": "gupt_mcp.app.Gupt",
    "جوبت_مكب_اب_جوبت_بوليسيس": "gupt_mcp.app.Gupt.policies",
    "جوبت_مكب_اب_جوبت_ريداكت": "gupt_mcp.app.Gupt.redact",
    "جوبت_مكب_اب_جوبت_ريداكت_جسون": "gupt_mcp.app.Gupt.redact_json",
    "جوبت_مكب_اب_جوبت_ريداكت_ملف": "gupt_mcp.app.Gupt.redact_file",
    "جوبت_مكب_اب_جوبت_ريستور": "gupt_mcp.app.Gupt.restore",
    "جوبت_مكب_اب_جوبت_ريستور_جسون": "gupt_mcp.app.Gupt.restore_json",
    "جوبت_مكب_اب_جوبت_ريستور_ملف": "gupt_mcp.app.Gupt.restore_file",
    "جوبت_مكب_اب_جوبت_سكان": "gupt_mcp.app.Gupt.scan",
    "جوبت_مكب_اب_جوبت_سكان_مسار": "gupt_mcp.app.Gupt.scan_path",
    "جوبت_مكب_اب_جوبت_فورجيت": "gupt_mcp.app.Gupt.forget",
    "جوبت_مكب_اب_جوبت_معلومات": "gupt_mcp.app.Gupt.info",
    "جوبت_مكب_اب_جوبت_ينتيتيس": "gupt_mcp.app.Gupt.entities",
    "جوبت_مكب_اب_فروم_ينف": "gupt_mcp.app.from_env",
    "جوبت_مكب_اوديت_ماك_سينك": "gupt_mcp.audit.make_sink",
    "جوبت_مكب_بوليسيس_الوس": "gupt_mcp.policies.allows",
    "جوبت_مكب_بوليسيس_ريسولف_بوليسي": "gupt_mcp.policies.resolve_policy",
    "جوبت_مكب_تشيكسومس_ابا_راوتينج_هل_فاليد": "gupt_mcp.checksums.aba_routing_is_valid",
    "جوبت_مكب_تشيكسومس_ادهار_هل_فاليد": "gupt_mcp.checksums.aadhaar_is_valid",
    "جوبت_مكب_تشيكسومس_اوستراليا_ابن_هل_فاليد": "gupt_mcp.checksums.australia_abn_is_valid",
    "جوبت_مكب_تشيكسومس_اوستراليا_تفن_هل_فاليد": "gupt_mcp.checksums.australia_tfn_is_valid",
    "جوبت_مكب_تشيكسومس_اوستراليا_ميديكار_هل_فاليد": "gupt_mcp.checksums.australia_medicare_is_valid",
    "جوبت_مكب_تشيكسومس_برازيل_كبف_هل_فاليد": "gupt_mcp.checksums.brazil_cpf_is_valid",
    "جوبت_مكب_تشيكسومس_برازيل_كنبج_هل_فاليد": "gupt_mcp.checksums.brazil_cnpj_is_valid",
    "جوبت_مكب_تشيكسومس_بورتوجال_نيف_هل_فاليد": "gupt_mcp.checksums.portugal_nif_is_valid",
    "جوبت_مكب_تشيكسومس_بولاند_بيسيل_هل_فاليد": "gupt_mcp.checksums.poland_pesel_is_valid",
    "جوبت_مكب_تشيكسومس_بيتكوين_ادريس_هل_فاليد": "gupt_mcp.checksums.bitcoin_address_is_valid",
    "جوبت_مكب_تشيكسومس_بيلجيوم_نرن_هل_فاليد": "gupt_mcp.checksums.belgium_nrn_is_valid",
    "جوبت_مكب_تشيكسومس_تشينا_ريسيدينت_يد_هل_فاليد": "gupt_mcp.checksums.china_resident_id_is_valid",
    "جوبت_مكب_تشيكسومس_توركي_تكن_هل_فاليد": "gupt_mcp.checksums.turkey_tckn_is_valid",
    "جوبت_مكب_تشيكسومس_ثيلاند_يد_هل_فاليد": "gupt_mcp.checksums.thailand_id_is_valid",
    "جوبت_مكب_تشيكسومس_جابان_مي_رقم_هل_فاليد": "gupt_mcp.checksums.japan_my_number_is_valid",
    "جوبت_مكب_تشيكسومس_جستين_تشيك_حرف": "gupt_mcp.checksums.gstin_check_char",
    "جوبت_مكب_تشيكسومس_جستين_هل_فاليد": "gupt_mcp.checksums.gstin_is_valid",
    "جوبت_مكب_تشيكسومس_جيرماني_تاكس_يد_هل_فاليد": "gupt_mcp.checksums.germany_tax_id_is_valid",
    "جوبت_مكب_تشيكسومس_دي_هل_فاليد": "gupt_mcp.checksums.dea_is_valid",
    "جوبت_مكب_تشيكسومس_ساوث_افريكا_يد_هل_فاليد": "gupt_mcp.checksums.south_africa_id_is_valid",
    "جوبت_مكب_تشيكسومس_ساودي_يد_هل_فاليد": "gupt_mcp.checksums.saudi_id_is_valid",
    "جوبت_مكب_تشيكسومس_سبين_دني_هل_فاليد": "gupt_mcp.checksums.spain_dni_is_valid",
    "جوبت_مكب_تشيكسومس_سويدين_بيرسونومير_هل_فاليد": "gupt_mcp.checksums.sweden_personnummer_is_valid",
    "جوبت_مكب_تشيكسومس_سينجابور_نريك_هل_فاليد": "gupt_mcp.checksums.singapore_nric_is_valid",
    "جوبت_مكب_تشيكسومس_فرانك_نير_هل_فاليد": "gupt_mcp.checksums.france_nir_is_valid",
    "جوبت_مكب_تشيكسومس_فيرهويف_تشيك_ديجيت": "gupt_mcp.checksums.verhoeff_check_digit",
    "جوبت_مكب_تشيكسومس_فيرهويف_هل_فاليد": "gupt_mcp.checksums.verhoeff_is_valid",
    "جوبت_مكب_تشيكسومس_فين_هل_فاليد": "gupt_mcp.checksums.vin_is_valid",
    "جوبت_مكب_تشيكسومس_فينلاند_هيتو_هل_فاليد": "gupt_mcp.checksums.finland_hetu_is_valid",
    "جوبت_مكب_تشيكسومس_كريديت_كارد_هل_فاليد": "gupt_mcp.checksums.credit_card_is_valid",
    "جوبت_مكب_تشيكسومس_لوهن_تشيك_ديجيت": "gupt_mcp.checksums.luhn_check_digit",
    "جوبت_مكب_تشيكسومس_لوهن_مجموع": "gupt_mcp.checksums.luhn_sum",
    "جوبت_مكب_تشيكسومس_لوهن_هل_فاليد": "gupt_mcp.checksums.luhn_is_valid",
    "جوبت_مكب_تشيكسومس_مود_97_هل_فاليد": "gupt_mcp.checksums.mod97_is_valid",
    "جوبت_مكب_تشيكسومس_نبي_هل_فاليد": "gupt_mcp.checksums.npi_is_valid",
    "جوبت_مكب_تشيكسومس_نز_يرد_هل_فاليد": "gupt_mcp.checksums.nz_ird_is_valid",
    "جوبت_مكب_تشيكسومس_نيثيرلاندس_بسن_هل_فاليد": "gupt_mcp.checksums.netherlands_bsn_is_valid",
    "جوبت_مكب_تشيكسومس_هونج_كونج_يد_هل_فاليد": "gupt_mcp.checksums.hong_kong_id_is_valid",
    "جوبت_مكب_تشيكسومس_واي_يميراتيس_يد_هل_فاليد": "gupt_mcp.checksums.uae_emirates_id_is_valid",
    "جوبت_مكب_تشيكسومس_وك_نهس_هل_فاليد": "gupt_mcp.checksums.uk_nhs_is_valid",
    "جوبت_مكب_تشيكسومس_يبان_هل_فاليد": "gupt_mcp.checksums.iban_is_valid",
    "جوبت_مكب_تشيكسومس_يتالي_فيسكال_كود_هل_فاليد": "gupt_mcp.checksums.italy_fiscal_code_is_valid",
    "جوبت_مكب_تشيكسومس_يسرايل_يد_هل_فاليد": "gupt_mcp.checksums.israel_id_is_valid",
    "جوبت_مكب_تشيكسومس_يمي_هل_فاليد": "gupt_mcp.checksums.imei_is_valid",
    "جوبت_مكب_ريداكتور_ريداكتور": "gupt_mcp.redactor.Redactor",
    "جوبت_مكب_ريداكتور_ريداكتور_ريداكت": "gupt_mcp.redactor.Redactor.redact",
    "جوبت_مكب_ريداكتور_ريداكتور_ريستور": "gupt_mcp.redactor.Redactor.restore",
    "جوبت_مكب_ريداكتور_ريداكتور_سكان": "gupt_mcp.redactor.Redactor.scan",
    "جوبت_مكب_ريداكتور_ريداكتور_ينتيتيس_فور": "gupt_mcp.redactor.Redactor.entities_for",
    "جوبت_مكب_ريداكتور_سيتينجس": "gupt_mcp.redactor.Settings",
    "جوبت_مكب_ريداكتور_ميرج_سبانس": "gupt_mcp.redactor.merge_spans",
    "جوبت_مكب_ريكوجنيزيرس_أساس_رول": "gupt_mcp.recognizers.base.Rule",
    "جوبت_مكب_ريكوجنيزيرس_أساس_رول_فروم_إعداد": "gupt_mcp.recognizers.base.rule_from_config",
    "جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول": "gupt_mcp.recognizers.base.CompiledRule",
    "جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول_بويلد": "gupt_mcp.recognizers.base.CompiledRule.build",
    "جوبت_مكب_ريكوجنيزيرس_أساس_كومبيليد_رول_سكور_عند": "gupt_mcp.recognizers.base.CompiledRule.score_at",
    "جوبت_مكب_ريكوجنيزيرس_سيكريتس_لوكس_ليك_ريل_سيكريت": "gupt_mcp.recognizers.secrets.looks_like_real_secret",
    "جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور": "gupt_mcp.structured.StructuredRedactor",
    "جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريداكت_جسون": "gupt_mcp.structured.StructuredRedactor.redact_json",
    "جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريداكت_كسف": "gupt_mcp.structured.StructuredRedactor.redact_csv",
    "جوبت_مكب_ستروكتوريد_ستروكتوريد_ريداكتور_ريستور_جسون": "gupt_mcp.structured.StructuredRedactor.restore_json",
    "جوبت_مكب_ستروكتوريد_ستروكتوريد_نتيجة": "gupt_mcp.structured.StructuredResult",
    "جوبت_مكب_ستروكتوريد_فيلد_هينتس": "gupt_mcp.structured.FieldHints",
    "جوبت_مكب_ستروكتوريد_فيلد_هينتس_بويلد": "gupt_mcp.structured.FieldHints.build",
    "جوبت_مكب_ستروكتوريد_فيلد_هينتس_ينتيتي_فور": "gupt_mcp.structured.FieldHints.entity_for",
    "جوبت_مكب_سيرفير_إنشاء_سيرفير": "gupt_mcp.server.create_server",
    "جوبت_مكب_سيرفير_مين": "gupt_mcp.server.main",
    "جوبت_مكب_فاولت_سيسيون": "gupt_mcp.vault.Session",
    "جوبت_مكب_فاولت_فاولت": "gupt_mcp.vault.Vault",
    "جوبت_مكب_فاولت_فاولت_إحصاءات": "gupt_mcp.vault.Vault.stats",
    "جوبت_مكب_فاولت_فاولت_افتح": "gupt_mcp.vault.Vault.open",
    "جوبت_مكب_فاولت_فاولت_جلب": "gupt_mcp.vault.Vault.get",
    "جوبت_مكب_فاولت_فاولت_فورجيت": "gupt_mcp.vault.Vault.forget",
    "جوبت_مكب_فيليس_ملف_ساندبوكس": "gupt_mcp.files.FileSandbox",
    "جوبت_مكب_فيليس_ملف_ساندبوكس_اقرأ_نص": "gupt_mcp.files.FileSandbox.read_text",
    "جوبت_مكب_فيليس_ملف_ساندبوكس_اكتب_نص": "gupt_mcp.files.FileSandbox.write_text",
    "جوبت_مكب_فيليس_ملف_ساندبوكس_ريسولف": "gupt_mcp.files.FileSandbox.resolve",
    "جوبت_مكب_فيليس_ملف_ساندبوكس_فروم_ديرس": "gupt_mcp.files.FileSandbox.from_dirs",
    "جوبت_مكب_فيليس_ملف_ساندبوكس_والك": "gupt_mcp.files.FileSandbox.walk",
    "جوبت_مكب_كلي_بويلد_بارسير": "gupt_mcp.cli.build_parser",
    "جوبت_مكب_كلي_كمد_بوليسيس": "gupt_mcp.cli.cmd_policies",
    "جوبت_مكب_كلي_كمد_ريداكت": "gupt_mcp.cli.cmd_redact",
    "جوبت_مكب_كلي_كمد_ريستور": "gupt_mcp.cli.cmd_restore",
    "جوبت_مكب_كلي_كمد_سكان": "gupt_mcp.cli.cmd_scan",
    "جوبت_مكب_كلي_كمد_سيرف": "gupt_mcp.cli.cmd_serve",
    "جوبت_مكب_كلي_كمد_ينتيتيس": "gupt_mcp.cli.cmd_entities",
    "جوبت_مكب_كلي_مين": "gupt_mcp.cli.main",
    "جوبت_مكب_وبيراتورس_توكين_بوك": "gupt_mcp.operators.TokenBook",
    "جوبت_مكب_وبيراتورس_توكين_بوك_التالي_فهرس": "gupt_mcp.operators.TokenBook.next_index",
    "جوبت_مكب_وبيراتورس_توكين_بوك_ريكورد": "gupt_mcp.operators.TokenBook.record",
    "جوبت_مكب_وبيراتورس_توكين_بوك_لوكوب": "gupt_mcp.operators.TokenBook.lookup",
    "جوبت_مكب_وبيراتورس_ريبلاسير": "gupt_mcp.operators.Replacer",
    "جوبت_مكب_وبيراتورس_ريبلاسير_ريبلاك": "gupt_mcp.operators.Replacer.replace",
    "جوبت_مكب_وبيراتورس_سينثيسيز": "gupt_mcp.operators.synthesize",
    "جوبت_مكب_وبيراتورس_فاليدات_تيمبلات": "gupt_mcp.operators.validate_template",
    "جوبت_مكب_وبيراتورس_ماسك_قيمة": "gupt_mcp.operators.mask_value",
    "جوبت_مكب_يرورس_اكسيس_دينيد_خطأ": "gupt_mcp.errors.AccessDeniedError",
    "جوبت_مكب_يرورس_جوبت_خطأ": "gupt_mcp.errors.GuptError",
    "جوبت_مكب_يرورس_ديتيكتيون_خطأ": "gupt_mcp.errors.DetectionError",
    "جوبت_مكب_يرورس_ريستور_خطأ": "gupt_mcp.errors.RestoreError",
    "جوبت_مكب_يرورس_سيسيون_نوت_فاوند_خطأ": "gupt_mcp.errors.SessionNotFoundError",
    "جوبت_مكب_يرورس_لو_كونفيدينك_خطأ": "gupt_mcp.errors.LowConfidenceError",
    "جوبت_مكب_يرورس_ونكنون_بوليسي_خطأ": "gupt_mcp.errors.UnknownPolicyError",
    "جوبت_مكب_يرورس_ينبوت_تو_لارج_خطأ": "gupt_mcp.errors.InputTooLargeError",
    "جوبت_مكب_يرورس_ينفاليد_ينبوت_خطأ": "gupt_mcp.errors.InvalidInputError",
    "جوبت_مكب_ينتيتيس_حسب_ريجيون": "gupt_mcp.entities.by_region",
    "جوبت_مكب_ينتيتيس_حسب_كاتيجوري": "gupt_mcp.entities.by_category",
    "جوبت_مكب_ينتيتيس_ينتيتي_معلومات": "gupt_mcp.entities.EntityInfo",
    "جوبت_مكب_ينجين_باتيرن_ينجين": "gupt_mcp.engine.PatternEngine",
    "جوبت_مكب_ينجين_باتيرن_ينجين_ديتيكت": "gupt_mcp.engine.PatternEngine.detect",
    "جوبت_مكب_ينجين_سباسي_نير_ينجين": "gupt_mcp.engine.SpacyNerEngine",
    "جوبت_مكب_ينجين_سباسي_نير_ينجين_ديتيكت": "gupt_mcp.engine.SpacyNerEngine.detect",
    "جوبت_مكب_ينجين_ستاكيد_ينجين": "gupt_mcp.engine.StackedEngine",
    "جوبت_مكب_ينجين_ستاكيد_ينجين_ديتيكت": "gupt_mcp.engine.StackedEngine.detect",
    "جوبت_مكب_ينجين_ينجين": "gupt_mcp.engine.Engine",
    "جوبت_مكب_ينجين_ينجين_ديتيكت": "gupt_mcp.engine.Engine.detect",
}

GUPT_MCP_CONSTS = {
    "جوبت_مكب_اب_افتراضي_ريتورن_CHARS": "gupt_mcp.app.DEFAULT_RETURN_CHARS",
    "جوبت_مكب_بوليسيس_ويلدكارد": "gupt_mcp.policies.WILDCARD",
    "جوبت_مكب_ريكوجنيزيرس_أساس_ID_TOKEN": "gupt_mcp.recognizers.base.ID_TOKEN",
    "جوبت_مكب_ريكوجنيزيرس_أساس_كونتيكست_BONUS": "gupt_mcp.recognizers.base.CONTEXT_BONUS",
    "جوبت_مكب_ريكوجنيزيرس_أساس_كونتيكست_MIN": "gupt_mcp.recognizers.base.CONTEXT_MIN",
    "جوبت_مكب_ريكوجنيزيرس_أساس_نافذة_AFTER": "gupt_mcp.recognizers.base.WINDOW_AFTER",
    "جوبت_مكب_ريكوجنيزيرس_أساس_نافذة_قبل": "gupt_mcp.recognizers.base.WINDOW_BEFORE",
    "جوبت_مكب_ريكوجنيزيرس_كور_DATE": "gupt_mcp.recognizers.core.DATE",
    "جوبت_مكب_ريكوجنيزيرس_كور_ID_TOKEN": "gupt_mcp.recognizers.core.ID_TOKEN",
    "جوبت_مكب_ريكوجنيزيرس_هيلثكار_ID_TOKEN": "gupt_mcp.recognizers.healthcare.ID_TOKEN",
    "جوبت_مكب_ريكوجنيزيرس_ينتيرناتيونال_ID_TOKEN": "gupt_mcp.recognizers.international.ID_TOKEN",
    "جوبت_مكب_ريكوجنيزيرس_ينديا_ID_TOKEN": "gupt_mcp.recognizers.india.ID_TOKEN",
    "جوبت_مكب_ستروكتوريد_HINT_SCORE": "gupt_mcp.structured.HINT_SCORE",
    "جوبت_مكب_سيرفير_ينستروكتيونس": "gupt_mcp.server.INSTRUCTIONS",
    "جوبت_مكب_وبيراتورس_افتراضي_تيمبلات": "gupt_mcp.operators.DEFAULT_TEMPLATE",
}

IMPORT_MODULES = ['gupt_mcp', 'gupt_mcp.app', 'gupt_mcp.audit', 'gupt_mcp.checksums', 'gupt_mcp.cli', 'gupt_mcp.config', 'gupt_mcp.engine', 'gupt_mcp.entities', 'gupt_mcp.errors', 'gupt_mcp.files', 'gupt_mcp.operators', 'gupt_mcp.policies', 'gupt_mcp.recognizers.base', 'gupt_mcp.recognizers.core', 'gupt_mcp.recognizers.healthcare', 'gupt_mcp.recognizers.india', 'gupt_mcp.recognizers.international', 'gupt_mcp.recognizers.secrets', 'gupt_mcp.redactor', 'gupt_mcp.server', 'gupt_mcp.structured', 'gupt_mcp.types', 'gupt_mcp.vault']
IMPORT_CHECK = r"(?<![\w.])(?:gupt_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GUPT_MCP_HELP = [
    "# gupt_mcp - مكتبة gupt_mcp للغة APL",
]

_GUPT_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gupt_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GUPT_MCP_CONSTS:
        return GUPT_MCP_CONSTS[word]
    if word in GUPT_MCP_FUNCS:
        return GUPT_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GUPT_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GUPT_MCP_TOKEN.sub(_gupt_mcp_replace, text)
