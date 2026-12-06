"""مولّد تلقائياً — مكتبة shodan لـ APL.

مكتبة shodan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shodan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHODAN_FUNCS = {
    "شودان_استثناء_API_خطأ": "shodan.exception.APIError",
    "شودان_استثناء_API_مهلة": "shodan.exception.APITimeout",
    "شودان_تدفق_تدفق": "shodan.stream.Stream",
    "شودان_تدفق_تدفق_اسن": "shodan.stream.Stream.asn",
    "شودان_تدفق_تدفق_اليرت": "shodan.stream.Stream.alert",
    "شودان_تدفق_تدفق_بانيرس": "shodan.stream.Stream.banners",
    "شودان_تدفق_تدفق_بورتس": "shodan.stream.Stream.ports",
    "شودان_تدفق_تدفق_تاجس": "shodan.stream.Stream.tags",
    "شودان_تدفق_تدفق_فولنس": "shodan.stream.Stream.vulns",
    "شودان_تدفق_تدفق_كاونتريس": "shodan.stream.Stream.countries",
    "شودان_تدفق_تدفق_كوستوم": "shodan.stream.Stream.custom",
    "شودان_ثريتنيت_ثريتنيت": "shodan.threatnet.Threatnet",
    "شودان_كلي_اليرت_اجريجات_فاسيت": "shodan.cli.alert.aggregate_facet",
    "شودان_كلي_كونفيرتير_أساس_كونفيرتير": "shodan.cli.converter.base.Converter",
    "شودان_كلي_كونفيرتير_أساس_كونفيرتير_بروسيس": "shodan.cli.converter.base.Converter.process",
    "شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير": "shodan.cli.converter.geojson.GeoJsonConverter",
    "شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_اكتب": "shodan.cli.converter.geojson.GeoJsonConverter.write",
    "شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_بروسيس": "shodan.cli.converter.geojson.GeoJsonConverter.process",
    "شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_فوتير": "shodan.cli.converter.geojson.GeoJsonConverter.footer",
    "شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_هيدير": "shodan.cli.converter.geojson.GeoJsonConverter.header",
    "شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير": "shodan.cli.converter.csvc.CsvConverter",
    "شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_بانير_فيلد": "shodan.cli.converter.csvc.CsvConverter.banner_field",
    "شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_بروسيس": "shodan.cli.converter.csvc.CsvConverter.process",
    "شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_سطّح": "shodan.cli.converter.csvc.CsvConverter.flatten",
    "شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير": "shodan.cli.converter.kml.KmlConverter",
    "شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_اكتب": "shodan.cli.converter.kml.KmlConverter.write",
    "شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_بروسيس": "shodan.cli.converter.kml.KmlConverter.process",
    "شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_فوتير": "shodan.cli.converter.kml.KmlConverter.footer",
    "شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_هيدير": "shodan.cli.converter.kml.KmlConverter.header",
    "شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير": "shodan.cli.converter.excel.ExcelConverter",
    "شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير_بانير_فيلد": "shodan.cli.converter.excel.ExcelConverter.banner_field",
    "شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير_بروسيس": "shodan.cli.converter.excel.ExcelConverter.process",
    "شودان_كلي_كونفيرتير_يماجيس_يماجيس_كونفيرتير": "shodan.cli.converter.images.ImagesConverter",
    "شودان_كلي_كونفيرتير_يماجيس_يماجيس_كونفيرتير_بروسيس": "shodan.cli.converter.images.ImagesConverter.process",
    "شودان_كلي_هوست_هوست_برينت_بريتي": "shodan.cli.host.host_print_pretty",
    "شودان_كلي_هوست_هوست_برينت_تسف": "shodan.cli.host.host_print_tsv",
    "شودان_كلي_هيلبيرس_اسينك_سبينير": "shodan.cli.helpers.async_spinner",
    "شودان_كلي_هيلبيرس_افتح_ستريمينج_ملف": "shodan.cli.helpers.open_streaming_file",
    "شودان_كلي_هيلبيرس_تيميستر": "shodan.cli.helpers.timestr",
    "شودان_كلي_هيلبيرس_جلب_ابي_مفتاح": "shodan.cli.helpers.get_api_key",
    "شودان_كلي_هيلبيرس_جلب_بانير_فيلد": "shodan.cli.helpers.get_banner_field",
    "شودان_كلي_هيلبيرس_صفّي_ويث_نيتماسك": "shodan.cli.helpers.filter_with_netmask",
    "شودان_كلي_هيلبيرس_طابق_فيلتيرس": "shodan.cli.helpers.match_filters",
    "شودان_كلي_هيلبيرس_هومانيز_ابي_بلان": "shodan.cli.helpers.humanize_api_plan",
    "شودان_كلي_هيلبيرس_يسكاب_بيانات": "shodan.cli.helpers.escape_data",
    "شودان_كلي_ورلدماب_اسي_طبّق": "shodan.cli.worldmap.AsciiMap",
    "شودان_كلي_ورلدماب_اسي_طبّق_دراو": "shodan.cli.worldmap.AsciiMap.draw",
    "شودان_كلي_ورلدماب_اسي_طبّق_ضبط_بيانات": "shodan.cli.worldmap.AsciiMap.set_data",
    "شودان_كلي_ورلدماب_اسي_طبّق_لاتلون_إلى_كوردس": "shodan.cli.worldmap.AsciiMap.latlon_to_coords",
    "شودان_كلي_ورلدماب_طبّق_اب": "shodan.cli.worldmap.MapApp",
    "شودان_كلي_ورلدماب_طبّق_اب_شغّل": "shodan.cli.worldmap.MapApp.run",
    "شودان_كلي_ورلدماب_طبّق_اب_فيتش_بيانات": "shodan.cli.worldmap.MapApp.fetch_data",
    "شودان_كلي_ورلدماب_لاونتش_طبّق": "shodan.cli.worldmap.launch_map",
    "شودان_كلي_ورلدماب_مين": "shodan.cli.worldmap.main",
    "شودان_كلينت_شودان": "shodan.client.Shodan",
    "شودان_كلينت_شودان_أضف_اليرت_نوتيفير": "shodan.client.Shodan.add_alert_notifier",
    "شودان_كلينت_شودان_إنشاء_اليرت": "shodan.client.Shodan.create_alert",
    "شودان_كلينت_شودان_احذف_اليرت": "shodan.client.Shodan.delete_alert",
    "شودان_كلينت_شودان_احذف_اليرت_نوتيفير": "shodan.client.Shodan.remove_alert_notifier",
    "شودان_كلينت_شودان_اليرت_تريجيرس": "shodan.client.Shodan.alert_triggers",
    "شودان_كلينت_شودان_اليرتس": "shodan.client.Shodan.alerts",
    "شودان_كلينت_شودان_بروتوكولس": "shodan.client.Shodan.protocols",
    "شودان_كلينت_شودان_بورتس": "shodan.client.Shodan.ports",
    "شودان_كلينت_شودان_ديسابل_اليرت_تريجير": "shodan.client.Shodan.disable_alert_trigger",
    "شودان_كلينت_شودان_سكان": "shodan.client.Shodan.scan",
    "شودان_كلينت_شودان_سكان_ستاتوس": "shodan.client.Shodan.scan_status",
    "شودان_كلينت_شودان_سكان_ينتيرنيت": "shodan.client.Shodan.scan_internet",
    "شودان_كلينت_شودان_سكانس": "shodan.client.Shodan.scans",
    "شودان_كلينت_شودان_سيرتش": "shodan.client.Shodan.search",
    "شودان_كلينت_شودان_سيرتش_توكينس": "shodan.client.Shodan.search_tokens",
    "شودان_كلينت_شودان_سيرتش_فاسيتس": "shodan.client.Shodan.search_facets",
    "شودان_كلينت_شودان_سيرتش_فيلتيرس": "shodan.client.Shodan.search_filters",
    "شودان_كلينت_شودان_سيرتش_كورسور": "shodan.client.Shodan.search_cursor",
    "شودان_كلينت_شودان_سيرفيسيس": "shodan.client.Shodan.services",
    "شودان_كلينت_شودان_عدد": "shodan.client.Shodan.count",
    "شودان_كلينت_شودان_كويريس": "shodan.client.Shodan.queries",
    "شودان_كلينت_شودان_كويريس_تاجس": "shodan.client.Shodan.queries_tags",
    "شودان_كلينت_شودان_كويريس_سيرتش": "shodan.client.Shodan.queries_search",
    "شودان_كلينت_شودان_معلومات": "shodan.client.Shodan.info",
    "شودان_كلينت_شودان_هوست": "shodan.client.Shodan.host",
    "شودان_كلينت_شودان_ونيجنور_اليرت_تريجير_نوتيفيكاتيون": "shodan.client.Shodan.unignore_alert_trigger_notification",
    "شودان_كلينت_شودان_يجنور_اليرت_تريجير_نوتيفيكاتيون": "shodan.client.Shodan.ignore_alert_trigger_notification",
    "شودان_كلينت_شودان_يديت_اليرت": "shodan.client.Shodan.edit_alert",
    "شودان_كلينت_شودان_ينابل_اليرت_تريجير": "shodan.client.Shodan.enable_alert_trigger",
    "شودان_هيلبيرس_إنشاء_فاسيت_نص": "shodan.helpers.create_facet_string",
    "شودان_هيلبيرس_ابي_ريكويست": "shodan.helpers.api_request",
    "شودان_هيلبيرس_افتح_ملف": "shodan.helpers.open_file",
    "شودان_هيلبيرس_اكتب_بانير": "shodan.helpers.write_banner",
    "شودان_هيلبيرس_جلب_سكرينشوت": "shodan.helpers.get_screenshot",
    "شودان_هيلبيرس_جلب_يب": "shodan.helpers.get_ip",
    "شودان_هيلبيرس_كرر_فيليس": "shodan.helpers.iterate_files",
    "شودان_هيلبيرس_هومانيز_بايتات": "shodan.helpers.humanize_bytes",
}

SHODAN_CONSTS = {
    "شودان_كلي_اليرت_MAX_QUERY_طول": "shodan.cli.alert.MAX_QUERY_LENGTH",
    "شودان_كلي_سيتينجس_شودان_إعداد_DIR": "shodan.cli.settings.SHODAN_CONFIG_DIR",
    "شودان_كلي_هيلبيرس_شودان_إعداد_DIR": "shodan.cli.helpers.SHODAN_CONFIG_DIR",
}

IMPORT_MODULES = ['shodan', 'shodan.cli.alert', 'shodan.cli.converter.base', 'shodan.cli.converter.csvc', 'shodan.cli.converter.excel', 'shodan.cli.converter.geojson', 'shodan.cli.converter.images', 'shodan.cli.converter.kml', 'shodan.cli.helpers', 'shodan.cli.host', 'shodan.cli.settings', 'shodan.cli.worldmap', 'shodan.client', 'shodan.exception', 'shodan.helpers', 'shodan.stream', 'shodan.threatnet']
IMPORT_CHECK = r"(?<![\w.])(?:shodan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHODAN_HELP = [
    "# shodan - مكتبة shodan للغة APL",
]

_SHODAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shodan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHODAN_CONSTS:
        return SHODAN_CONSTS[word]
    if word in SHODAN_FUNCS:
        return SHODAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHODAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHODAN_TOKEN.sub(_shodan_replace, text)
