"""مولّد تلقائياً — مكتبة m3u8 لـ APL.

مكتبة m3u8 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية m3u8، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

M3U8_FUNCS = {
    "م_3_و_8_بارسير_احذف_كوتيس": "m3u8.parser.remove_quotes",
    "م_3_و_8_بارسير_احذف_كوتيس_بارسير": "m3u8.parser.remove_quotes_parser",
    "م_3_و_8_بارسير_بارس": "m3u8.parser.parse",
    "م_3_و_8_بارسير_بارس_خطأ": "m3u8.parser.ParseError",
    "م_3_و_8_بارسير_جلب_سيجمينت_كوستوم_قيمة": "m3u8.parser.get_segment_custom_value",
    "م_3_و_8_بارسير_ساف_سيجمينت_كوستوم_قيمة": "m3u8.parser.save_segment_custom_value",
    "م_3_و_8_بارسير_فورمات_تاريخ_وقت": "m3u8.parser.format_date_time",
    "م_3_و_8_بارسير_كاست_تاريخ_وقت": "m3u8.parser.cast_date_time",
    "م_3_و_8_بارسير_نص_إلى_أسطر": "m3u8.parser.string_to_lines",
    "م_3_و_8_بارسير_نورماليز_اتريبوت": "m3u8.parser.normalize_attribute",
    "م_3_و_8_حمّل": "m3u8.load",
    "م_3_و_8_فيرسيون_ماتشينج_جلب_فيرسيون": "m3u8.version_matching.get_version",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_IV_ين_يكستكسكي": "m3u8.version_matching_rules.ValidIVInEXTXKEY",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_IV_ين_يكستكسكي_فاليدات": "m3u8.version_matching_rules.ValidIVInEXTXKEY.validate",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_فلوتينج_بوينت_يكستينف": "m3u8.version_matching_rules.ValidFloatingPointEXTINF",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_فلوتينج_بوينت_يكستينف_فاليدات": "m3u8.version_matching_rules.ValidFloatingPointEXTINF.validate",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_يكستكسبيتيرانج_ور_يكستكسيفراميسونلي": "m3u8.version_matching_rules.ValidEXTXBYTERANGEOrEXTXIFRAMESONLY",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فاليد_يكستكسبيتيرانج_ور_يكستكسيفراميسونلي_فاليدات": "m3u8.version_matching_rules.ValidEXTXBYTERANGEOrEXTXIFRAMESONLY.validate",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس": "m3u8.version_matching_rules.VersionMatchRuleBase",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس_جلب_خطأ": "m3u8.version_matching_rules.VersionMatchRuleBase.get_error",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_طابق_رول_أساس_فاليدات": "m3u8.version_matching_rules.VersionMatchRuleBase.validate",
    "م_3_و_8_فيرسيون_ماتشينج_روليس_فيرسيون_ماتشينج_خطأ": "m3u8.version_matching_rules.VersionMatchingError",
    "م_3_و_8_فيرسيون_ماتشينج_فاليد_ين_كل_روليس": "m3u8.version_matching.valid_in_all_rules",
    "م_3_و_8_فيرسيون_ماتشينج_فاليدات": "m3u8.version_matching.validate",
    "م_3_و_8_لودس": "m3u8.loads",
    "م_3_و_8_موديل_I_فرام_بليليست": "m3u8.model.IFramePlaylist",
    "م_3_و_8_موديل_M3U8": "m3u8.model.M3U8",
    "م_3_و_8_موديل_M3U8_أضف_بليليست": "m3u8.model.M3U8.add_playlist",
    "م_3_و_8_موديل_M3U8_أضف_رينديتيون_ريبورت": "m3u8.model.M3U8.add_rendition_report",
    "م_3_و_8_موديل_M3U8_أضف_سيجمينت": "m3u8.model.M3U8.add_segment",
    "م_3_و_8_موديل_M3U8_أضف_ميديا": "m3u8.model.M3U8.add_media",
    "م_3_و_8_موديل_M3U8_أضف_يفرام_بليليست": "m3u8.model.M3U8.add_iframe_playlist",
    "م_3_و_8_موديل_M3U8_أضف_يماج_بليليست": "m3u8.model.M3U8.add_image_playlist",
    "م_3_و_8_موديل_M3U8_دومبس": "m3u8.model.M3U8.dumps",
    "م_3_و_8_موديل_M3U8_فرّغ": "m3u8.model.M3U8.dump",
    "م_3_و_8_موديل_بارتيال_سيجمينت": "m3u8.model.PartialSegment",
    "م_3_و_8_موديل_بارتيال_سيجمينت_دومبس": "m3u8.model.PartialSegment.dumps",
    "م_3_و_8_موديل_بارتيال_سيجمينت_قائمة": "m3u8.model.PartialSegmentList",
    "م_3_و_8_موديل_بدء": "m3u8.model.Start",
    "م_3_و_8_موديل_بريلود_هينت": "m3u8.model.PreloadHint",
    "م_3_و_8_موديل_بريلود_هينت_دومبس": "m3u8.model.PreloadHint.dumps",
    "م_3_و_8_موديل_بليليست": "m3u8.model.Playlist",
    "م_3_و_8_موديل_بليليست_قائمة": "m3u8.model.PlaylistList",
    "م_3_و_8_موديل_تاج_قائمة": "m3u8.model.TagList",
    "م_3_و_8_موديل_تاريخ_مدى": "m3u8.model.DateRange",
    "م_3_و_8_موديل_تاريخ_مدى_دومبس": "m3u8.model.DateRange.dumps",
    "م_3_و_8_موديل_تاريخ_مدى_قائمة": "m3u8.model.DateRangeList",
    "م_3_و_8_موديل_تدفق_معلومات": "m3u8.model.StreamInfo",
    "م_3_و_8_موديل_تيليس": "m3u8.model.Tiles",
    "م_3_و_8_موديل_تيليس_دومبس": "m3u8.model.Tiles.dumps",
    "م_3_و_8_موديل_جد_مفتاح": "m3u8.model.find_key",
    "م_3_و_8_موديل_جزء_ينفورماتيون": "m3u8.model.PartInformation",
    "م_3_و_8_موديل_جزء_ينفورماتيون_دومبس": "m3u8.model.PartInformation.dumps",
    "م_3_و_8_موديل_دينورماليز_اتريبوت": "m3u8.model.denormalize_attribute",
    "م_3_و_8_موديل_رقم_إلى_نص": "m3u8.model.number_to_string",
    "م_3_و_8_موديل_رينديتيون_ريبورت": "m3u8.model.RenditionReport",
    "م_3_و_8_موديل_رينديتيون_ريبورت_دومبس": "m3u8.model.RenditionReport.dumps",
    "م_3_و_8_موديل_رينديتيون_ريبورت_قائمة": "m3u8.model.RenditionReportList",
    "م_3_و_8_موديل_سكيب": "m3u8.model.Skip",
    "م_3_و_8_موديل_سكيب_دومبس": "m3u8.model.Skip.dumps",
    "م_3_و_8_موديل_سيجمينت": "m3u8.model.Segment",
    "م_3_و_8_موديل_سيجمينت_أضف_جزء": "m3u8.model.Segment.add_part",
    "م_3_و_8_موديل_سيجمينت_دومبس": "m3u8.model.Segment.dumps",
    "م_3_و_8_موديل_سيجمينت_قائمة": "m3u8.model.SegmentList",
    "م_3_و_8_موديل_سيجمينت_قائمة_حسب_مفتاح": "m3u8.model.SegmentList.by_key",
    "م_3_و_8_موديل_سيجمينت_قائمة_دومبس": "m3u8.model.SegmentList.dumps",
    "م_3_و_8_موديل_سيرفير_كونترول": "m3u8.model.ServerControl",
    "م_3_و_8_موديل_سيرفير_كونترول_دومبس": "m3u8.model.ServerControl.dumps",
    "م_3_و_8_موديل_سيسيون_بيانات": "m3u8.model.SessionData",
    "م_3_و_8_موديل_سيسيون_بيانات_دومبس": "m3u8.model.SessionData.dumps",
    "م_3_و_8_موديل_سيسيون_بيانات_قائمة": "m3u8.model.SessionDataList",
    "م_3_و_8_موديل_سيسيون_مفتاح": "m3u8.model.SessionKey",
    "م_3_و_8_موديل_كوتيد": "m3u8.model.quoted",
    "م_3_و_8_موديل_كونتينت_ستيرينج": "m3u8.model.ContentSteering",
    "م_3_و_8_موديل_كونتينت_ستيرينج_دومبس": "m3u8.model.ContentSteering.dumps",
    "م_3_و_8_موديل_مالفورميد_بليليست_خطأ": "m3u8.model.MalformedPlaylistError",
    "م_3_و_8_موديل_مفتاح": "m3u8.model.Key",
    "م_3_و_8_موديل_ميديا": "m3u8.model.Media",
    "م_3_و_8_موديل_ميديا_دومبس": "m3u8.model.Media.dumps",
    "م_3_و_8_موديل_ميديا_قائمة": "m3u8.model.MediaList",
    "م_3_و_8_موديل_يماج_بليليست": "m3u8.model.ImagePlaylist",
    "م_3_و_8_موديل_ينيتياليزاتيون_سيكتيون": "m3u8.model.InitializationSection",
    "م_3_و_8_ميكسينس_أساس_مسار_ميكسين": "m3u8.mixins.BasePathMixin",
    "م_3_و_8_ميكسينس_أساس_مسار_ميكسين_جلب_مسار_فروم_وري": "m3u8.mixins.BasePathMixin.get_path_from_uri",
    "م_3_و_8_ميكسينس_مجمّع_أساس_مسار_ميكسين": "m3u8.mixins.GroupedBasePathMixin",
    "م_3_و_8_هتبكلينت_HTTPS_هاندلير": "m3u8.httpclient.HTTPSHandler",
    "م_3_و_8_هتبكلينت_افتراضي_HTTP_كلينت": "m3u8.httpclient.DefaultHTTPClient",
    "م_3_و_8_هتبكلينت_افتراضي_HTTP_كلينت_دونلود": "m3u8.httpclient.DefaultHTTPClient.download",
}

M3U8_CONSTS = {
}

IMPORT_MODULES = ['m3u8', 'm3u8.httpclient', 'm3u8.mixins', 'm3u8.model', 'm3u8.parser', 'm3u8.version_matching', 'm3u8.version_matching_rules']
IMPORT_CHECK = r"(?<![\w.])(?:m3u8)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

M3U8_HELP = [
    "# m3u8 - مكتبة m3u8 للغة APL",
]

_M3U8_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _m3u8_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in M3U8_CONSTS:
        return M3U8_CONSTS[word]
    if word in M3U8_FUNCS:
        return M3U8_FUNCS[word] + (open_paren or "")
    return match.group(0)


def M3U8_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _M3U8_TOKEN.sub(_m3u8_replace, text)
