#!/usr/bin/env python3
"""
link_quran_citations.py
Validates and standardizes Quranic citations into clickable Markdown links:
﴿...﴾ [السورة: الآية](https://quran.com/<surah_id>/<ayah_id>)
"""

import re
import sys

SURAH_NAMES = {
    "الفاتحة": 1, "البقرة": 2, "آل عمران": 3, "النساء": 4, "المائدة": 5, "الأنعام": 6,
    "الأعراف": 7, "الأنفال": 8, "التوبة": 9, "يونس": 10, "هود": 11, "يوسف": 12,
    "الرعد": 13, "إبراهيم": 14, "الحجر": 15, "النحل": 16, "الإسراء": 17, "الكهف": 18,
    "مريم": 19, "طه": 20, "الأنبياء": 21, "الحج": 22, "المؤمنون": 23, "النور": 24,
    "الفرقان": 25, "الشعراء": 26, "النمل": 27, "القصص": 28, "العنكبوت": 29, "الروم": 30,
    "لقمان": 31, "السجدة": 32, "الأحزاب": 33, "سبأ": 34, "فاطر": 35, "يس": 36,
    "الصافات": 37, "ص": 38, "الزمر": 39, "غافر": 40, "فصلت": 41, "الشورى": 42,
    "الزخرف": 43, "الدخان": 44, "الجاثية": 45, "الأحقاف": 46, "محمد": 47, "الفتح": 48,
    "الحجرات": 49, "ق": 50, "الذاريات": 51, "الطور": 52, "النجم": 53, "القمر": 54,
    "الرحمن": 55, "الواقعة": 56, "الحديد": 57, "المجادلة": 58, "الحشر": 59, "الممتحنة": 60,
    "الصف": 61, "الجمعة": 62, "المنافقون": 63, "التغابن": 64, "الطلاق": 65, "التحريم": 66,
    "الملك": 67, "القلم": 68, "الحاقة": 69, "المعارج": 70, "نوح": 71, "الجن": 72,
    "المزمل": 73, "المدثر": 74, "القيامة": 75, "الإنسان": 76, "المرسلات": 77, "النبأ": 78,
    "النازعات": 79, "عبس": 80, "التكوير": 81, "الانفطار": 82, "المطففين": 83, "الانشقاق": 84,
    "البروج": 85, "الطارق": 86, "الأعلى": 87, "الغاشية": 88, "الفجر": 89, "البلد": 90,
    "الشمس": 91, "الليل": 92, "الضحى": 93, "الشرح": 94, "التين": 95, "العلق": 96,
    "القدر": 97, "البينة": 98, "الزلزلة": 99, "العاديات": 100, "القارعة": 101, "التكاثر": 102,
    "العصر": 103, "الهمزة": 104, "الفيل": 105, "قريش": 106, "الماعون": 107, "الكوثر": 108,
    "الكافرون": 109, "النصر": 110, "المسد": 111, "الإخلاص": 112, "الفلق": 113, "الناس": 114
}

AR_DIGITS = '٠١٢٣٤٥٦٧٨٩'
def ar_to_int(s):
    val = 0
    for ch in s:
        if ch in AR_DIGITS: val = val * 10 + AR_DIGITS.index(ch)
        elif ch.isdigit(): val = val * 10 + int(ch)
    return val

def _norm_surah_name(name):
    """Strip diacritics and normalize Arabic letters for exact surah matching."""
    cleaned = re.sub(r'[\u064B-\u065F\u0670\u0640\s]', '', name)
    cleaned = re.sub(r'[إأآا]', 'ا', cleaned)
    cleaned = cleaned.replace('ة', 'ه').replace('ى', 'ي')
    return cleaned


SURAH_NORM = {_norm_surah_name(k): v for k, v in SURAH_NAMES.items()}


def standardize_quran_links(text):
    # Matches patterns like: [البقرة: ١٩٦] not followed by (https://quran.com...)
    def repl(m):
        full = m.group(0)
        surah = m.group(1).strip()
        ayah_str = m.group(2).strip()
        
        # Check if already followed by url
        end_pos = m.end()
        if text[end_pos:end_pos+4] == '(htt':
            return full
            
        surah_id = SURAH_NAMES.get(surah) or SURAH_NORM.get(_norm_surah_name(surah))
                    
        if surah_id:
            ayah_id = ar_to_int(ayah_str)
            return f"[{surah}: {ayah_str}](https://quran.com/{surah_id}/{ayah_id})"
        return full

    return re.sub(r'\[([^\:\]]+)\:\s*([٠-٩\d]+)\]', repl, text)

if __name__ == '__main__':
    sample = "قال تعالى: ﴿فَإِنْ أُحْصِرْتُمْ﴾ [البقرة: ١٩٦] و﴿فَإِذَا حُيِّيتُمْ﴾ [النساء: ٨٦]"
    print(standardize_quran_links(sample))
