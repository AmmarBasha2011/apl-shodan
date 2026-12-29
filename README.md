Last updated: 2026-12-06

# مكتبة shodan للغة APL

مكتبة shodan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `shodan`.

## التثبيت

```
عمار مكتبة تحميل shodan
```

أو من داخل مشروعك:

```apl
استورد shodan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `shodan`، فلازم تكون متسطبة:

```
pip install shodan
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 92، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شودان_استثناء_API_خطأ` | `shodan.exception.APIError` | دالة |
| `شودان_استثناء_API_مهلة` | `shodan.exception.APITimeout` | دالة |
| `شودان_تدفق_تدفق` | `shodan.stream.Stream` | دالة |
| `شودان_تدفق_تدفق_اسن` | `shodan.stream.Stream.asn` | دالة |
| `شودان_تدفق_تدفق_اليرت` | `shodan.stream.Stream.alert` | دالة |
| `شودان_تدفق_تدفق_بانيرس` | `shodan.stream.Stream.banners` | دالة |
| `شودان_تدفق_تدفق_بورتس` | `shodan.stream.Stream.ports` | دالة |
| `شودان_تدفق_تدفق_تاجس` | `shodan.stream.Stream.tags` | دالة |
| `شودان_تدفق_تدفق_فولنس` | `shodan.stream.Stream.vulns` | دالة |
| `شودان_تدفق_تدفق_كاونتريس` | `shodan.stream.Stream.countries` | دالة |
| `شودان_تدفق_تدفق_كوستوم` | `shodan.stream.Stream.custom` | دالة |
| `شودان_ثريتنيت_ثريتنيت` | `shodan.threatnet.Threatnet` | دالة |
| `شودان_كلي_اليرت_اجريجات_فاسيت` | `shodan.cli.alert.aggregate_facet` | دالة |
| `شودان_كلي_كونفيرتير_أساس_كونفيرتير` | `shodan.cli.converter.base.Converter` | دالة |
| `شودان_كلي_كونفيرتير_أساس_كونفيرتير_بروسيس` | `shodan.cli.converter.base.Converter.process` | دالة |
| `شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير` | `shodan.cli.converter.geojson.GeoJsonConverter` | دالة |
| `شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_اكتب` | `shodan.cli.converter.geojson.GeoJsonConverter.write` | دالة |
| `شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_بروسيس` | `shodan.cli.converter.geojson.GeoJsonConverter.process` | دالة |
| `شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_فوتير` | `shodan.cli.converter.geojson.GeoJsonConverter.footer` | دالة |
| `شودان_كلي_كونفيرتير_جيوجسون_جيو_جسون_كونفيرتير_هيدير` | `shodan.cli.converter.geojson.GeoJsonConverter.header` | دالة |
| `شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير` | `shodan.cli.converter.csvc.CsvConverter` | دالة |
| `شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_بانير_فيلد` | `shodan.cli.converter.csvc.CsvConverter.banner_field` | دالة |
| `شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_بروسيس` | `shodan.cli.converter.csvc.CsvConverter.process` | دالة |
| `شودان_كلي_كونفيرتير_كسفك_كسف_كونفيرتير_سطّح` | `shodan.cli.converter.csvc.CsvConverter.flatten` | دالة |
| `شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير` | `shodan.cli.converter.kml.KmlConverter` | دالة |
| `شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_اكتب` | `shodan.cli.converter.kml.KmlConverter.write` | دالة |
| `شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_بروسيس` | `shodan.cli.converter.kml.KmlConverter.process` | دالة |
| `شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_فوتير` | `shodan.cli.converter.kml.KmlConverter.footer` | دالة |
| `شودان_كلي_كونفيرتير_كمل_كمل_كونفيرتير_هيدير` | `shodan.cli.converter.kml.KmlConverter.header` | دالة |
| `شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير` | `shodan.cli.converter.excel.ExcelConverter` | دالة |
| `شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير_بانير_فيلد` | `shodan.cli.converter.excel.ExcelConverter.banner_field` | دالة |
| `شودان_كلي_كونفيرتير_يكسيل_يكسيل_كونفيرتير_بروسيس` | `shodan.cli.converter.excel.ExcelConverter.process` | دالة |
| `شودان_كلي_كونفيرتير_يماجيس_يماجيس_كونفيرتير` | `shodan.cli.converter.images.ImagesConverter` | دالة |
| `شودان_كلي_كونفيرتير_يماجيس_يماجيس_كونفيرتير_بروسيس` | `shodan.cli.converter.images.ImagesConverter.process` | دالة |
| `شودان_كلي_هوست_هوست_برينت_بريتي` | `shodan.cli.host.host_print_pretty` | دالة |
| `شودان_كلي_هوست_هوست_برينت_تسف` | `shodan.cli.host.host_print_tsv` | دالة |
| `شودان_كلي_هيلبيرس_اسينك_سبينير` | `shodan.cli.helpers.async_spinner` | دالة |
| `شودان_كلي_هيلبيرس_افتح_ستريمينج_ملف` | `shodan.cli.helpers.open_streaming_file` | دالة |
| `شودان_كلي_هيلبيرس_تيميستر` | `shodan.cli.helpers.timestr` | دالة |
| `شودان_كلي_هيلبيرس_جلب_ابي_مفتاح` | `shodan.cli.helpers.get_api_key` | دالة |
| `شودان_كلي_هيلبيرس_جلب_بانير_فيلد` | `shodan.cli.helpers.get_banner_field` | دالة |
| `شودان_كلي_هيلبيرس_صفّي_ويث_نيتماسك` | `shodan.cli.helpers.filter_with_netmask` | دالة |
| `شودان_كلي_هيلبيرس_طابق_فيلتيرس` | `shodan.cli.helpers.match_filters` | دالة |
| `شودان_كلي_هيلبيرس_هومانيز_ابي_بلان` | `shodan.cli.helpers.humanize_api_plan` | دالة |
| `شودان_كلي_هيلبيرس_يسكاب_بيانات` | `shodan.cli.helpers.escape_data` | دالة |
| `شودان_كلي_ورلدماب_اسي_طبّق` | `shodan.cli.worldmap.AsciiMap` | دالة |
| `شودان_كلي_ورلدماب_اسي_طبّق_دراو` | `shodan.cli.worldmap.AsciiMap.draw` | دالة |
| `شودان_كلي_ورلدماب_اسي_طبّق_ضبط_بيانات` | `shodan.cli.worldmap.AsciiMap.set_data` | دالة |
| `شودان_كلي_ورلدماب_اسي_طبّق_لاتلون_إلى_كوردس` | `shodan.cli.worldmap.AsciiMap.latlon_to_coords` | دالة |
| `شودان_كلي_ورلدماب_طبّق_اب` | `shodan.cli.worldmap.MapApp` | دالة |
| `شودان_كلي_ورلدماب_طبّق_اب_شغّل` | `shodan.cli.worldmap.MapApp.run` | دالة |
| `شودان_كلي_ورلدماب_طبّق_اب_فيتش_بيانات` | `shodan.cli.worldmap.MapApp.fetch_data` | دالة |
| `شودان_كلي_ورلدماب_لاونتش_طبّق` | `shodan.cli.worldmap.launch_map` | دالة |
| `شودان_كلي_ورلدماب_مين` | `shodan.cli.worldmap.main` | دالة |
| `شودان_كلينت_شودان` | `shodan.client.Shodan` | دالة |
| `شودان_كلينت_شودان_أضف_اليرت_نوتيفير` | `shodan.client.Shodan.add_alert_notifier` | دالة |
| `شودان_كلينت_شودان_إنشاء_اليرت` | `shodan.client.Shodan.create_alert` | دالة |
| `شودان_كلينت_شودان_احذف_اليرت` | `shodan.client.Shodan.delete_alert` | دالة |
| `شودان_كلينت_شودان_احذف_اليرت_نوتيفير` | `shodan.client.Shodan.remove_alert_notifier` | دالة |
| `شودان_كلينت_شودان_اليرت_تريجيرس` | `shodan.client.Shodan.alert_triggers` | دالة |
| `شودان_كلينت_شودان_اليرتس` | `shodan.client.Shodan.alerts` | دالة |
| `شودان_كلينت_شودان_بروتوكولس` | `shodan.client.Shodan.protocols` | دالة |
| `شودان_كلينت_شودان_بورتس` | `shodan.client.Shodan.ports` | دالة |
| `شودان_كلينت_شودان_ديسابل_اليرت_تريجير` | `shodan.client.Shodan.disable_alert_trigger` | دالة |
| `شودان_كلينت_شودان_سكان` | `shodan.client.Shodan.scan` | دالة |
| `شودان_كلينت_شودان_سكان_ستاتوس` | `shodan.client.Shodan.scan_status` | دالة |
| `شودان_كلينت_شودان_سكان_ينتيرنيت` | `shodan.client.Shodan.scan_internet` | دالة |
| `شودان_كلينت_شودان_سكانس` | `shodan.client.Shodan.scans` | دالة |
| `شودان_كلينت_شودان_سيرتش` | `shodan.client.Shodan.search` | دالة |
| `شودان_كلينت_شودان_سيرتش_توكينس` | `shodan.client.Shodan.search_tokens` | دالة |
| `شودان_كلينت_شودان_سيرتش_فاسيتس` | `shodan.client.Shodan.search_facets` | دالة |
| `شودان_كلينت_شودان_سيرتش_فيلتيرس` | `shodan.client.Shodan.search_filters` | دالة |
| `شودان_كلينت_شودان_سيرتش_كورسور` | `shodan.client.Shodan.search_cursor` | دالة |
| `شودان_كلينت_شودان_سيرفيسيس` | `shodan.client.Shodan.services` | دالة |
| `شودان_كلينت_شودان_عدد` | `shodan.client.Shodan.count` | دالة |
| `شودان_كلينت_شودان_كويريس` | `shodan.client.Shodan.queries` | دالة |
| `شودان_كلينت_شودان_كويريس_تاجس` | `shodan.client.Shodan.queries_tags` | دالة |
| `شودان_كلينت_شودان_كويريس_سيرتش` | `shodan.client.Shodan.queries_search` | دالة |
| `شودان_كلينت_شودان_معلومات` | `shodan.client.Shodan.info` | دالة |
| `شودان_كلينت_شودان_هوست` | `shodan.client.Shodan.host` | دالة |
| `شودان_كلينت_شودان_ونيجنور_اليرت_تريجير_نوتيفيكاتيون` | `shodan.client.Shodan.unignore_alert_trigger_notification` | دالة |
| `شودان_كلينت_شودان_يجنور_اليرت_تريجير_نوتيفيكاتيون` | `shodan.client.Shodan.ignore_alert_trigger_notification` | دالة |
| `شودان_كلينت_شودان_يديت_اليرت` | `shodan.client.Shodan.edit_alert` | دالة |
| `شودان_كلينت_شودان_ينابل_اليرت_تريجير` | `shodan.client.Shodan.enable_alert_trigger` | دالة |
| `شودان_هيلبيرس_إنشاء_فاسيت_نص` | `shodan.helpers.create_facet_string` | دالة |
| `شودان_هيلبيرس_ابي_ريكويست` | `shodan.helpers.api_request` | دالة |
| `شودان_هيلبيرس_افتح_ملف` | `shodan.helpers.open_file` | دالة |
| `شودان_هيلبيرس_اكتب_بانير` | `shodan.helpers.write_banner` | دالة |
| `شودان_هيلبيرس_جلب_سكرينشوت` | `shodan.helpers.get_screenshot` | دالة |
| `شودان_هيلبيرس_جلب_يب` | `shodan.helpers.get_ip` | دالة |
| `شودان_هيلبيرس_كرر_فيليس` | `shodan.helpers.iterate_files` | دالة |
| `شودان_هيلبيرس_هومانيز_بايتات` | `shodan.helpers.humanize_bytes` | دالة |
| `شودان_كلي_اليرت_MAX_QUERY_طول` | `shodan.cli.alert.MAX_QUERY_LENGTH` | ثابت |
| `شودان_كلي_سيتينجس_شودان_إعداد_DIR` | `shodan.cli.settings.SHODAN_CONFIG_DIR` | ثابت |
| `شودان_كلي_هيلبيرس_شودان_إعداد_DIR` | `shodan.cli.helpers.SHODAN_CONFIG_DIR` | ثابت |
