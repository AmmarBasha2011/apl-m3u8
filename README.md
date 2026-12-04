# مكتبة m3u8 للغة APL

مكتبة m3u8 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `m3u8`.

## التثبيت

```
عمار مكتبة تحميل m3u8
```

أو من داخل مشروعك:

```apl
استورد m3u8
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `m3u8`، فلازم تكون متسطبة:

```
pip install m3u8
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 88، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `م_3_و_8_بارسير_احذف_كوتيس` | `m3u8.parser.remove_quotes` | دالة |
| `م_3_و_8_بارسير_احذف_كوتيس_بارسير` | `m3u8.parser.remove_quotes_parser` | دالة |
| `م_3_و_8_بارسير_بارس` | `m3u8.parser.parse` | دالة |
| `م_3_و_8_بارسير_بارس_خطأ` | `m3u8.parser.ParseError` | دالة |
| `م_3_و_8_بارسير_جلب_سيجمينت_كوستوم_قيمة` | `m3u8.parser.get_segment_custom_value` | دالة |
| `م_3_و_8_بارسير_ساف_سيجمينت_كوستوم_قيمة` | `m3u8.parser.save_segment_custom_value` | دالة |
| `م_3_و_8_بارسير_فورمات_تاريخ_وقت` | `m3u8.parser.format_date_time` | دالة |
| `م_3_و_8_بارسير_كاست_تاريخ_وقت` | `m3u8.parser.cast_date_time` | دالة |
| `م_3_و_8_بارسير_نص_إلى_أسطر` | `m3u8.parser.string_to_lines` | دالة |
| `م_3_و_8_بارسير_نورماليز_اتريبوت` | `m3u8.parser.normalize_attribute` | دالة |
| `م_3_و_8_حمّل` | `m3u8.load` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_جلب_فيرسيون` | `m3u8.version_matching.get_version` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_IV_ين_يكستكسكي` | `m3u8.version_matching_rules.ValidIVInEXTXKEY` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_IV_ين_يكستكسكي_فاليدات` | `m3u8.version_matching_rules.ValidIVInEXTXKEY.validate` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_فلوتينج_بوينت_يكستينف` | `m3u8.version_matching_rules.ValidFloatingPointEXTINF` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_فلوتينج_بوينت_يكستينف_فاليدات` | `m3u8.version_matching_rules.ValidFloatingPointEXTINF.validate` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_يكستكسبيتيرانج_ور_يكستكسيفراميسونلي` | `m3u8.version_matching_rules.ValidEXTXBYTERANGEOrEXTXIFRAMESONLY` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_يكستكسبيتيرانج_ور_يكستكسيفراميسونلي_فاليدات` | `m3u8.version_matching_rules.ValidEXTXBYTERANGEOrEXTXIFRAMESONLY.validate` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس` | `m3u8.version_matching_rules.VersionMatchRuleBase` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس_جلب_خطأ` | `m3u8.version_matching_rules.VersionMatchRuleBase.get_error` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس_فاليدات` | `m3u8.version_matching_rules.VersionMatchRuleBase.validate` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_ماتشينج_خطأ` | `m3u8.version_matching_rules.VersionMatchingError` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_فاليد_ين_كل_روليس` | `m3u8.version_matching.valid_in_all_rules` | دالة |
| `م_3_و_8_فيرسيون_ماتشينج_فاليدات` | `m3u8.version_matching.validate` | دالة |
| `م_3_و_8_لودس` | `m3u8.loads` | دالة |
| `م_3_و_8_موديل_I_فرام_بليليست` | `m3u8.model.IFramePlaylist` | دالة |
| `م_3_و_8_موديل_M3U8` | `m3u8.model.M3U8` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_بليليست` | `m3u8.model.M3U8.add_playlist` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_رينديتيون_ريبورت` | `m3u8.model.M3U8.add_rendition_report` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_سيجمينت` | `m3u8.model.M3U8.add_segment` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_ميديا` | `m3u8.model.M3U8.add_media` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_يفرام_بليليست` | `m3u8.model.M3U8.add_iframe_playlist` | دالة |
| `م_3_و_8_موديل_M3U8_أضف_يماج_بليليست` | `m3u8.model.M3U8.add_image_playlist` | دالة |
| `م_3_و_8_موديل_M3U8_دومبس` | `m3u8.model.M3U8.dumps` | دالة |
| `م_3_و_8_موديل_M3U8_فرّغ` | `m3u8.model.M3U8.dump` | دالة |
| `م_3_و_8_موديل_بارتيال_سيجمينت` | `m3u8.model.PartialSegment` | دالة |
| `م_3_و_8_موديل_بارتيال_سيجمينت_دومبس` | `m3u8.model.PartialSegment.dumps` | دالة |
| `م_3_و_8_موديل_بارتيال_سيجمينت_قائمة` | `m3u8.model.PartialSegmentList` | دالة |
| `م_3_و_8_موديل_بدء` | `m3u8.model.Start` | دالة |
| `م_3_و_8_موديل_بريلود_هينت` | `m3u8.model.PreloadHint` | دالة |
| `م_3_و_8_موديل_بريلود_هينت_دومبس` | `m3u8.model.PreloadHint.dumps` | دالة |
| `م_3_و_8_موديل_بليليست` | `m3u8.model.Playlist` | دالة |
| `م_3_و_8_موديل_بليليست_قائمة` | `m3u8.model.PlaylistList` | دالة |
| `م_3_و_8_موديل_تاج_قائمة` | `m3u8.model.TagList` | دالة |
| `م_3_و_8_موديل_تاريخ_مدى` | `m3u8.model.DateRange` | دالة |
| `م_3_و_8_موديل_تاريخ_مدى_دومبس` | `m3u8.model.DateRange.dumps` | دالة |
| `م_3_و_8_موديل_تاريخ_مدى_قائمة` | `m3u8.model.DateRangeList` | دالة |
| `م_3_و_8_موديل_تدفق_معلومات` | `m3u8.model.StreamInfo` | دالة |
| `م_3_و_8_موديل_تيليس` | `m3u8.model.Tiles` | دالة |
| `م_3_و_8_موديل_تيليس_دومبس` | `m3u8.model.Tiles.dumps` | دالة |
| `م_3_و_8_موديل_جد_مفتاح` | `m3u8.model.find_key` | دالة |
| `م_3_و_8_موديل_جزء_ينفورماتيون` | `m3u8.model.PartInformation` | دالة |
| `م_3_و_8_موديل_جزء_ينفورماتيون_دومبس` | `m3u8.model.PartInformation.dumps` | دالة |
| `م_3_و_8_موديل_دينورماليز_اتريبوت` | `m3u8.model.denormalize_attribute` | دالة |
| `م_3_و_8_موديل_رقم_إلى_نص` | `m3u8.model.number_to_string` | دالة |
| `م_3_و_8_موديل_رينديتيون_ريبورت` | `m3u8.model.RenditionReport` | دالة |
| `م_3_و_8_موديل_رينديتيون_ريبورت_دومبس` | `m3u8.model.RenditionReport.dumps` | دالة |
| `م_3_و_8_موديل_رينديتيون_ريبورت_قائمة` | `m3u8.model.RenditionReportList` | دالة |
| `م_3_و_8_موديل_سكيب` | `m3u8.model.Skip` | دالة |
| `م_3_و_8_موديل_سكيب_دومبس` | `m3u8.model.Skip.dumps` | دالة |
| `م_3_و_8_موديل_سيجمينت` | `m3u8.model.Segment` | دالة |
| `م_3_و_8_موديل_سيجمينت_أضف_جزء` | `m3u8.model.Segment.add_part` | دالة |
| `م_3_و_8_موديل_سيجمينت_دومبس` | `m3u8.model.Segment.dumps` | دالة |
| `م_3_و_8_موديل_سيجمينت_قائمة` | `m3u8.model.SegmentList` | دالة |
| `م_3_و_8_موديل_سيجمينت_قائمة_حسب_مفتاح` | `m3u8.model.SegmentList.by_key` | دالة |
| `م_3_و_8_موديل_سيجمينت_قائمة_دومبس` | `m3u8.model.SegmentList.dumps` | دالة |
| `م_3_و_8_موديل_سيرفير_كونترول` | `m3u8.model.ServerControl` | دالة |
| `م_3_و_8_موديل_سيرفير_كونترول_دومبس` | `m3u8.model.ServerControl.dumps` | دالة |
| `م_3_و_8_موديل_سيسيون_بيانات` | `m3u8.model.SessionData` | دالة |
| `م_3_و_8_موديل_سيسيون_بيانات_دومبس` | `m3u8.model.SessionData.dumps` | دالة |
| `م_3_و_8_موديل_سيسيون_بيانات_قائمة` | `m3u8.model.SessionDataList` | دالة |
| `م_3_و_8_موديل_سيسيون_مفتاح` | `m3u8.model.SessionKey` | دالة |
| `م_3_و_8_موديل_كوتيد` | `m3u8.model.quoted` | دالة |
| `م_3_و_8_موديل_كونتينت_ستيرينج` | `m3u8.model.ContentSteering` | دالة |
| `م_3_و_8_موديل_كونتينت_ستيرينج_دومبس` | `m3u8.model.ContentSteering.dumps` | دالة |
| `م_3_و_8_موديل_مالفورميد_بليليست_خطأ` | `m3u8.model.MalformedPlaylistError` | دالة |
| `م_3_و_8_موديل_مفتاح` | `m3u8.model.Key` | دالة |
| `م_3_و_8_موديل_ميديا` | `m3u8.model.Media` | دالة |
| `م_3_و_8_موديل_ميديا_دومبس` | `m3u8.model.Media.dumps` | دالة |
| `م_3_و_8_موديل_ميديا_قائمة` | `m3u8.model.MediaList` | دالة |
| `م_3_و_8_موديل_يماج_بليليست` | `m3u8.model.ImagePlaylist` | دالة |
| `م_3_و_8_موديل_ينيتياليزاتيون_سيكتيون` | `m3u8.model.InitializationSection` | دالة |
| `م_3_و_8_ميكسينس_أساس_مسار_ميكسين` | `m3u8.mixins.BasePathMixin` | دالة |
| `م_3_و_8_ميكسينس_أساس_مسار_ميكسين_جلب_مسار_فروم_وري` | `m3u8.mixins.BasePathMixin.get_path_from_uri` | دالة |
| `م_3_و_8_ميكسينس_مجمّع_أساس_مسار_ميكسين` | `m3u8.mixins.GroupedBasePathMixin` | دالة |
| `م_3_و_8_هتبكلينت_HTTPS_هاندلير` | `m3u8.httpclient.HTTPSHandler` | دالة |
| `م_3_و_8_هتبكلينت_افتراضي_HTTP_كلينت` | `m3u8.httpclient.DefaultHTTPClient` | دالة |
| `م_3_و_8_هتبكلينت_افتراضي_HTTP_كلينت_دونلود` | `m3u8.httpclient.DefaultHTTPClient.download` | دالة |
