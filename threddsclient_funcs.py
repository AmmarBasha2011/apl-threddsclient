"""مولّد تلقائياً — مكتبة threddsclient لـ APL.

مكتبة threddsclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية threddsclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THREDDSCLIENT_FUNCS = {
    "ثريدسكلينت_كاتالوج_جد_داتاسيتس": "threddsclient.catalog.find_datasets",
    "ثريدسكلينت_كاتالوج_جد_ريفيرينسيس": "threddsclient.catalog.find_references",
    "ثريدسكلينت_كاتالوج_سكيب_باتيرن": "threddsclient.catalog.skip_pattern",
    "ثريدسكلينت_كاتالوج_فلات_داتاسيتس": "threddsclient.catalog.flat_datasets",
    "ثريدسكلينت_كاتالوج_فلات_ريفيرينسيس": "threddsclient.catalog.flat_references",
    "ثريدسكلينت_كاتالوج_كاتالوج": "threddsclient.catalog.Catalog",
    "ثريدسكلينت_كاتالوج_كاتالوج_جلب_سيرفيسيس": "threddsclient.catalog.Catalog.get_services",
    "ثريدسكلينت_كاتالوج_كاتالوج_دونلود_ورلس": "threddsclient.catalog.Catalog.download_urls",
    "ثريدسكلينت_كاتالوج_كاتالوج_فلات_داتاسيتس": "threddsclient.catalog.Catalog.flat_datasets",
    "ثريدسكلينت_كاتالوج_كاتالوج_فلات_ريفيرينسيس": "threddsclient.catalog.Catalog.flat_references",
    "ثريدسكلينت_كاتالوج_كاتالوج_وبينداب_ورلس": "threddsclient.catalog.Catalog.opendap_urls",
    "ثريدسكلينت_كلينت_اقرأ_كسمل": "threddsclient.client.read_xml",
    "ثريدسكلينت_كلينت_اقرأ_ورل": "threddsclient.client.read_url",
    "ثريدسكلينت_كلينت_دونلود_ورلس": "threddsclient.client.download_urls",
    "ثريدسكلينت_كلينت_كراول": "threddsclient.client.crawl",
    "ثريدسكلينت_كلينت_وبينداب_ورلس": "threddsclient.client.opendap_urls",
    "ثريدسكلينت_نوديس_داتاسيت": "threddsclient.nodes.Dataset",
    "ثريدسكلينت_نوديس_داتاسيت_هل_كوليكتيون": "threddsclient.nodes.Dataset.is_collection",
    "ثريدسكلينت_نوديس_ديريكت_داتاسيت": "threddsclient.nodes.DirectDataset",
    "ثريدسكلينت_نوديس_ديريكت_داتاسيت_اكسيس_ورل": "threddsclient.nodes.DirectDataset.access_url",
    "ثريدسكلينت_نوديس_ديريكت_داتاسيت_دونلود_ورل": "threddsclient.nodes.DirectDataset.download_url",
    "ثريدسكلينت_نوديس_ديريكت_داتاسيت_وبينداب_ورل": "threddsclient.nodes.DirectDataset.opendap_url",
    "ثريدسكلينت_نوديس_ديريكت_داتاسيت_ومس_ورل": "threddsclient.nodes.DirectDataset.wms_url",
    "ثريدسكلينت_نوديس_سيرفيك": "threddsclient.nodes.Service",
    "ثريدسكلينت_نوديس_كاتالوج_ريف": "threddsclient.nodes.CatalogRef",
    "ثريدسكلينت_نوديس_كاتالوج_ريف_فولو": "threddsclient.nodes.CatalogRef.follow",
    "ثريدسكلينت_نوديس_كوليكتيون_داتاسيت": "threddsclient.nodes.CollectionDataset",
    "ثريدسكلينت_نوديس_كوليكتيون_داتاسيت_هل_كوليكتيون": "threddsclient.nodes.CollectionDataset.is_collection",
    "ثريدسكلينت_نوديس_نود": "threddsclient.nodes.Node",
    "ثريدسكلينت_وتيلس_حجم_ين_بايتات": "threddsclient.utils.size_in_bytes",
    "ثريدسكلينت_وتيلس_فيكس_كاتالوج_ورل": "threddsclient.utils.fix_catalog_url",
    "ثريدسكلينت_وتيلس_كونستروكت_ورل": "threddsclient.utils.construct_url",
}

THREDDSCLIENT_CONSTS = {
}

IMPORT_MODULES = ['threddsclient', 'threddsclient.catalog', 'threddsclient.client', 'threddsclient.nodes', 'threddsclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:threddsclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THREDDSCLIENT_HELP = [
    "# threddsclient - مكتبة threddsclient للغة APL",
]

_THREDDSCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _threddsclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THREDDSCLIENT_CONSTS:
        return THREDDSCLIENT_CONSTS[word]
    if word in THREDDSCLIENT_FUNCS:
        return THREDDSCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THREDDSCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THREDDSCLIENT_TOKEN.sub(_threddsclient_replace, text)
