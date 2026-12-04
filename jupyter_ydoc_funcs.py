"""مولّد تلقائياً — مكتبة jupyter_ydoc لـ APL.

مكتبة jupyter_ydoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_ydoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_YDOC_FUNCS = {
    "جوبيتير_يدوك_وتيلس_كاست_كل": "jupyter_ydoc.utils.cast_all",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك": "jupyter_ydoc.ybasedoc.YBaseDoc",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_اجيت": "jupyter_ydoc.ybasedoc.YBaseDoc.aget",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_اسيت": "jupyter_ydoc.ybasedoc.YBaseDoc.aset",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_اسيت_بروجريسيفيلي": "jupyter_ydoc.ybasedoc.YBaseDoc.aset_progressively",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_جلب": "jupyter_ydoc.ybasedoc.YBaseDoc.get",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_ضبط": "jupyter_ydoc.ybasedoc.YBaseDoc.set",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_وبسيرف": "jupyter_ydoc.ybasedoc.YBaseDoc.observe",
    "جوبيتير_يدوك_يباسيدوك_Y_أساس_دوك_ونوبسيرف": "jupyter_ydoc.ybasedoc.YBaseDoc.unobserve",
    "جوبيتير_يدوك_يبلوب_Y_بلوب": "jupyter_ydoc.yblob.YBlob",
    "جوبيتير_يدوك_يبلوب_Y_بلوب_جلب": "jupyter_ydoc.yblob.YBlob.get",
    "جوبيتير_يدوك_يبلوب_Y_بلوب_ضبط": "jupyter_ydoc.yblob.YBlob.set",
    "جوبيتير_يدوك_يبلوب_Y_بلوب_وبسيرف": "jupyter_ydoc.yblob.YBlob.observe",
    "جوبيتير_يدوك_يفيل_Y_ملف": "jupyter_ydoc.yfile.YFile",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك": "jupyter_ydoc.ynotebook.YNotebook",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_ألحق_سيل": "jupyter_ydoc.ynotebook.YNotebook.append_cell",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_إنشاء_يسيل": "jupyter_ydoc.ynotebook.YNotebook.create_ycell",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_اجيت": "jupyter_ydoc.ynotebook.YNotebook.aget",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_اسيت": "jupyter_ydoc.ynotebook.YNotebook.aset",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_اسيت_بروجريسيفيلي": "jupyter_ydoc.ynotebook.YNotebook.aset_progressively",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_جلب": "jupyter_ydoc.ynotebook.YNotebook.get",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_جلب_سيل": "jupyter_ydoc.ynotebook.YNotebook.get_cell",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_ضبط": "jupyter_ydoc.ynotebook.YNotebook.set",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_ضبط_سيل": "jupyter_ydoc.ynotebook.YNotebook.set_cell",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_ضبط_يسيل": "jupyter_ydoc.ynotebook.YNotebook.set_ycell",
    "جوبيتير_يدوك_ينوتيبوك_Y_نوتيبوك_وبسيرف": "jupyter_ydoc.ynotebook.YNotebook.observe",
    "جوبيتير_يدوك_يونيكود_Y_ونيكود": "jupyter_ydoc.yunicode.YUnicode",
    "جوبيتير_يدوك_يونيكود_Y_ونيكود_جلب": "jupyter_ydoc.yunicode.YUnicode.get",
    "جوبيتير_يدوك_يونيكود_Y_ونيكود_ضبط": "jupyter_ydoc.yunicode.YUnicode.set",
    "جوبيتير_يدوك_يونيكود_Y_ونيكود_وبسيرف": "jupyter_ydoc.yunicode.YUnicode.observe",
}

JUPYTER_YDOC_CONSTS = {
    "جوبيتير_يدوك_ينوتيبوك_نبفورمات_MAJOR_فيرسيون": "jupyter_ydoc.ynotebook.NBFORMAT_MAJOR_VERSION",
    "جوبيتير_يدوك_ينوتيبوك_نبفورمات_MINOR_فيرسيون": "jupyter_ydoc.ynotebook.NBFORMAT_MINOR_VERSION",
    "جوبيتير_يدوك_يونيكود_سيميلاريتي_ثريشولد": "jupyter_ydoc.yunicode.SIMILARITY_THREESHOLD",
}

IMPORT_MODULES = ['jupyter_ydoc', 'jupyter_ydoc.utils', 'jupyter_ydoc.ybasedoc', 'jupyter_ydoc.yblob', 'jupyter_ydoc.yfile', 'jupyter_ydoc.ynotebook', 'jupyter_ydoc.yunicode']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_ydoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_YDOC_HELP = [
    "# jupyter_ydoc - مكتبة jupyter_ydoc للغة APL",
]

_JUPYTER_YDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_ydoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_YDOC_CONSTS:
        return JUPYTER_YDOC_CONSTS[word]
    if word in JUPYTER_YDOC_FUNCS:
        return JUPYTER_YDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_YDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_YDOC_TOKEN.sub(_jupyter_ydoc_replace, text)
