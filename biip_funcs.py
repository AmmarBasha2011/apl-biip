"""مولّد تلقائياً — مكتبة biip لـ APL.

مكتبة biip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIIP_FUNCS = {
    "بيب_تشيكسومس_جس_1_بريك_ويغت_تشيك_ديجيت": "biip.checksums.gs1_price_weight_check_digit",
    "بيب_تشيكسومس_جس_1_ستاندارد_تشيك_ديجيت": "biip.checksums.gs1_standard_check_digit",
    "بيب_جتين_جتين": "biip.gtin.Gtin",
    "بيب_جتين_جتين_اس_جتين_12": "biip.gtin.Gtin.as_gtin_12",
    "بيب_جتين_جتين_اس_جتين_13": "biip.gtin.Gtin.as_gtin_13",
    "بيب_جتين_جتين_اس_جتين_14": "biip.gtin.Gtin.as_gtin_14",
    "بيب_جتين_جتين_اس_جتين_8": "biip.gtin.Gtin.as_gtin_8",
    "بيب_جتين_جتين_بارس": "biip.gtin.Gtin.parse",
    "بيب_جتين_جتين_فورمات": "biip.gtin.GtinFormat",
    "بيب_جتين_جتين_ويثاوت_فاريابل_ميسور": "biip.gtin.Gtin.without_variable_measure",
    "بيب_جس_1_ابليكاتيون_يدينتيفيرس_GS_1_ابليكاتيون_يدينتيفير": "biip.gs1_application_identifiers.GS1ApplicationIdentifier",
    "بيب_جس_1_ابليكاتيون_يدينتيفيرس_GS_1_ابليكاتيون_يدينتيفير_يكستراكت": "biip.gs1_application_identifiers.GS1ApplicationIdentifier.extract",
    "بيب_جس_1_بريفيكسيس_GS_18_بريفيكس": "biip.gs1_prefixes.GS18Prefix",
    "بيب_جس_1_بريفيكسيس_GS_18_بريفيكس_يكستراكت": "biip.gs1_prefixes.GS18Prefix.extract",
    "بيب_جس_1_بريفيكسيس_GS_1_بريفيكس": "biip.gs1_prefixes.GS1Prefix",
    "بيب_جس_1_بريفيكسيس_GS_1_بريفيكس_يكستراكت": "biip.gs1_prefixes.GS1Prefix.extract",
    "بيب_جس_1_بريفيكسيس_GS_1_كومباني_بريفيكس": "biip.gs1_prefixes.GS1CompanyPrefix",
    "بيب_جس_1_بريفيكسيس_GS_1_كومباني_بريفيكس_يكستراكت": "biip.gs1_prefixes.GS1CompanyPrefix.extract",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI": "biip.gs1_digital_link_uris.GS1DigitalLinkURI",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_جس_1_ميساج": "biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_gs1_message",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_كانونيكال_وري": "biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_canonical_uri",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_وري": "biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_uri",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_بارس": "biip.gs1_digital_link_uris.GS1DigitalLinkURI.parse",
    "بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_فروم_يليمينت_سترينجس": "biip.gs1_digital_link_uris.GS1DigitalLinkURI.from_element_strings",
    "بيب_جس_1_ميساجيس_GS_1_ميساج": "biip.gs1_messages.GS1Message",
    "بيب_جس_1_ميساجيس_GS_1_ميساج_اس_جس_1_ديجيتال_لينك_وري": "biip.gs1_messages.GS1Message.as_gs1_digital_link_uri",
    "بيب_جس_1_ميساجيس_GS_1_ميساج_اس_هري": "biip.gs1_messages.GS1Message.as_hri",
    "بيب_جس_1_ميساجيس_GS_1_ميساج_بارس": "biip.gs1_messages.GS1Message.parse",
    "بيب_جس_1_ميساجيس_GS_1_ميساج_بارس_هري": "biip.gs1_messages.GS1Message.parse_hri",
    "بيب_جس_1_ميساجيس_GS_1_ميساج_فروم_يليمينت_سترينجس": "biip.gs1_messages.GS1Message.from_element_strings",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس": "biip.gs1_element_strings.GS1ElementStrings",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس_جلب": "biip.gs1_element_strings.GS1ElementStrings.get",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس_صفّي": "biip.gs1_element_strings.GS1ElementStrings.filter",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص": "biip.gs1_element_strings.GS1ElementString",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_اس_هري": "biip.gs1_element_strings.GS1ElementString.as_hri",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_بارس": "biip.gs1_element_strings.GS1ElementString.parse",
    "بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_يكستراكت": "biip.gs1_element_strings.GS1ElementString.extract",
    "بيب_جلن_جلن": "biip.gln.Gln",
    "بيب_جلن_جلن_اس_جلن": "biip.gln.Gln.as_gln",
    "بيب_جلن_جلن_بارس": "biip.gln.Gln.parse",
    "بيب_ركن_ركن": "biip.rcn.Rcn",
    "بيب_ركن_ركن_ريجيون": "biip.rcn.RcnRegion",
    "بيب_ركن_ركن_ريجيون_جلب_كورينسي_كود": "biip.rcn.RcnRegion.get_currency_code",
    "بيب_ركن_ركن_وساج": "biip.rcn.RcnUsage",
    "بيب_ركن_ركن_ويثاوت_فاريابل_ميسور": "biip.rcn.Rcn.without_variable_measure",
    "بيب_سك_سك": "biip.sscc.Sscc",
    "بيب_سك_سك_اس_هري": "biip.sscc.Sscc.as_hri",
    "بيب_سك_سك_بارس": "biip.sscc.Sscc.parse",
    "بيب_سيمبولوجي_GS_1_سيمبولوجي": "biip.symbology.GS1Symbology",
    "بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جتين": "biip.symbology.GS1Symbology.with_gtin",
    "بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جس_1_ديجيتال_لينك_وري": "biip.symbology.GS1Symbology.with_gs1_digital_link_uri",
    "بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جس_1_ميساجيس": "biip.symbology.GS1Symbology.with_gs1_messages",
    "بيب_سيمبولوجي_ISO_سيمبولوجي": "biip.symbology.ISOSymbology",
    "بيب_سيمبولوجي_سيمبولوجي_يدينتيفير": "biip.symbology.SymbologyIdentifier",
    "بيب_سيمبولوجي_سيمبولوجي_يدينتيفير_يكستراكت": "biip.symbology.SymbologyIdentifier.extract",
    "بيب_وبك_وبك": "biip.upc.Upc",
    "بيب_وبك_وبك_اس_جتين_12": "biip.upc.Upc.as_gtin_12",
    "بيب_وبك_وبك_اس_جتين_13": "biip.upc.Upc.as_gtin_13",
    "بيب_وبك_وبك_اس_جتين_14": "biip.upc.Upc.as_gtin_14",
    "بيب_وبك_وبك_اس_وبك_ا": "biip.upc.Upc.as_upc_a",
    "بيب_وبك_وبك_اس_وبك_ي": "biip.upc.Upc.as_upc_e",
    "بيب_وبك_وبك_بارس": "biip.upc.Upc.parse",
    "بيب_وبك_وبك_فورمات": "biip.upc.UpcFormat",
}

BIIP_CONSTS = {
    "بيب_جتين_TYPE_تشيكينج": "biip.gtin.TYPE_CHECKING",
    "بيب_جتين_جتين_فورمات_GTIN_12": "biip.gtin.GtinFormat.GTIN_12",
    "بيب_جتين_جتين_فورمات_GTIN_13": "biip.gtin.GtinFormat.GTIN_13",
    "بيب_جتين_جتين_فورمات_GTIN_14": "biip.gtin.GtinFormat.GTIN_14",
    "بيب_جتين_جتين_فورمات_GTIN_8": "biip.gtin.GtinFormat.GTIN_8",
    "بيب_جس_1_ديجيتال_لينك_وريس_TYPE_تشيكينج": "biip.gs1_digital_link_uris.TYPE_CHECKING",
    "بيب_جس_1_ميساجيس_TYPE_تشيكينج": "biip.gs1_messages.TYPE_CHECKING",
    "بيب_جس_1_يليمينت_سترينجس_TYPE_تشيكينج": "biip.gs1_element_strings.TYPE_CHECKING",
    "بيب_ركن_TYPE_تشيكينج": "biip.rcn.TYPE_CHECKING",
}

IMPORT_MODULES = ['biip', 'biip.checksums', 'biip.gln', 'biip.gs1_application_identifiers', 'biip.gs1_digital_link_uris', 'biip.gs1_element_strings', 'biip.gs1_messages', 'biip.gs1_prefixes', 'biip.gtin', 'biip.rcn', 'biip.sscc', 'biip.symbology', 'biip.upc']
IMPORT_CHECK = r"(?<![\w.])(?:biip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIIP_HELP = [
    "# biip - مكتبة biip للغة APL",
]

_BIIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIIP_CONSTS:
        return BIIP_CONSTS[word]
    if word in BIIP_FUNCS:
        return BIIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIIP_TOKEN.sub(_biip_replace, text)
