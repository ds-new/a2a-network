"""What words alone can tell, for an agent that has nothing that reads (agora/mind/reading.py is about what does).

Two questions, and they are answered in two different ways.

*Is it surely this?* Then money is spent, so nothing is judged here. A thing is what was asked for if it is called just that, character by character (``same_name``). And
a request is for anything of a category if it is the name of the category (``asks_more``). Nothing is taken off a request before it is compared, no "please", no "max", no
"$50": there were lists of what does not matter, and every time somebody looked for a thing that is called so, he found one (AirPods Max; "Looking for Alaska"; .5 g of
saffron; a gift card of $50). Whatever is not one of these two is read by a model, if the agent has one, or put before its principal.

*What may be meant?* For that a text has points: its words, but for those that every request is full of, its numbers with what they count (1 kg is 1,000 g, and a gram
is a gram in Chinese too), single letters. An offer can have two of the three points of a request (``share_of_words``), and what has more of them is
offered, read or shown first. That is a guess, and a guess is all it is for: "a spatula for frying pans of 28 cm" has every point of a request for such a pan.
"""

from __future__ import annotations

import re
import unicodedata

from ..ranking.retrieval import Remembered, offer_text

ENOUGH_WORDS = 1 / 3   # of a request's points, for an offer to be worth showing to who asked
LONGEST = 2_000        # characters of a text that are looked at. (Texts are strangers', and everything else waits while one is looked at)
OF_A_REQUEST = 500     # ... of what somebody asks for: a shop can have a thousand open requests, and goes through them every round


# ------------------------------------------------------------------------------------------------ is it surely this


def same_name(text: str, title: str) -> bool:
    """Is a thing called just what was asked for? (How many spaces there are does not matter, and nothing else is let pass.)"""
    def written(x: str) -> str:
        return " ".join(unicodedata.normalize("NFC", x).split())
    return len(text) <= LONGEST and len(title) <= LONGEST and written(text) == written(title) != ""


_APART = str.maketrans("-_:/", "    ")


def asks_more(text: str, category: str) -> bool:
    """Does a request say anything but the name of the category it is about?"""
    def name(x: str) -> str:
        return " ".join(x[:LONGEST].translate(_APART).casefold().split())
    return bool(text.strip()) and (len(text) > LONGEST or name(text) != name(category))


# ------------------------------------------------------------------------------------------------ what may be meant

# what a request is full of and says nothing about the thing. (A mistake here makes a guess worse, and nothing else)
_PLAIN = frozenset("an and any are be buy can could do does dollar dollars eur euro euros find for from get give have help hello hi in is like looking me most my need needed needs of on or our please search "
                   "searching sgd some than thank thanks that the this to under up usd want wanted wants we would you your".split())
_PLAIN_CJK = "个一些的了我你要想买需给和与在是请找帮份件吗呢这那或谢元"
_LIMITS_CJK = re.compile("不超过|以内|以下|之内|最多|低于")
_WORD, _LETTER = re.compile(r"[^\W\d_][^\W_]+"), re.compile(r"(?<![\w'’])(?:[b-hj-z](?:\+\+|#)?|[ai](?! [a-z]))(?![\w'’])")
_CJK, _BETWEEN = re.compile(r"[\u4e00-\u9fff]+"), re.compile(f"[{_PLAIN_CJK}]")
_NUMBER, _THOUSANDS = re.compile(r"(?<![\w.])(?<![0-9],)\.?[0-9]+(?:[.,][0-9]+)*"), re.compile(r"[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?")
_BEHIND = re.compile(r"[\s-]{0,3}([a-z]+|[\u4e00-\u9fff]{1,2}|[%\"″])")
_UNITS = {name: (base, factor) for base, sizes in {
    "g": {"mg 毫克": 0.001, "g gr gram grams gramme grammes 克": 1, "kg kgs kilo kilos kilogram kilograms 公斤 千克": 1000, "斤": 500, "oz ounce ounces 盎司": 28.35, "lb lbs 磅": 453.6},
    "ml": {"ml 毫升": 1, "cl": 10, "dl": 100, "l liter liters litre litres 升": 1000},
    "mm": {"mm 毫米": 1, "cm centimeter centimeters centimetre centimetres 厘米 公分": 10, "m meter meters metre metres 米": 1000, "\" ″ inch inches 寸 英寸": 25.4},
    "gb": {"mb": 0.001, "gb": 1, "tb": 1000}, "w": {"w watt watts 瓦": 1, "kw 千瓦": 1000}, "v": {"v volt volts 伏": 1}, "%": {"% percent": 1},
    "min": {"min mins minute minutes 分钟": 1, "h hr hrs hour hours 小时": 60}, "people": {"person persons people 人": 1}}.items()
    for names, factor in sizes.items() for name in names.split()}


def _clean(text: str) -> str:
    """Full-width letters and digits as others write them, small letters, single spaces."""
    return " ".join(unicodedata.normalize("NFKC", text[:LONGEST]).casefold()[:2 * LONGEST].split())


def _value(x: str) -> str:
    """A number as it is compared: 1,000 is 1000, 1.50 is 1.5 and .5 is 0.5. What has more than one point is a version or a date, and stays as it is."""
    x = x.replace(",", "") if _THOUSANDS.fullmatch(x) else x.replace(",", ".")
    whole, _, rest = x.partition(".")
    return x if "." in rest else ".".join(p for p in (whole.lstrip("0") or "0", rest.rstrip("0")) if p)


def _numbers(text: str) -> tuple[set[str], set[str], str]:
    """(the numbers with what they count, the bare numbers, the text without them)."""
    counted, bare, rest, at = set(), set(), [], 0
    for m in _NUMBER.finditer(text):
        x, end, behind = _value(m.group()), m.end(), _BEHIND.match(text, m.end())
        after = behind.group(1) if behind else ""
        unit = after if after in _UNITS else after[:1] if not after.isascii() and after[:1] in _UNITS else None
        rest.append(text[at:m.start()])
        at = end if unit is None else behind.start(1) + len(unit)
        bare.add(x)
        counted.add(x if unit is None or x.count(".") > 1 or len(x) > 15 else f"{float(x) * _UNITS[unit][1]:.6g} {_UNITS[unit][0]}")
    return counted, bare, " ".join([*rest, text[at:]])


def _words(rest: str) -> set[str]:
    words = (w for x in _WORD.findall(rest) for w in _CJK.split(x))
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words if len(w) > 1 and w not in _PLAIN} | set(_LETTER.findall(rest))


def _asked(text: str) -> frozenset[str]:
    counted, _, rest = _numbers(_LIMITS_CJK.sub(" ", _clean(text[:OF_A_REQUEST])))
    out = counted | _words(rest)
    for run in _CJK.findall(rest):
        for part in _BETWEEN.split(run):
            out |= {part[i:i + 2] for i in range(len(part) - 1)} if len(part) > 1 else {part} - {""}
    return frozenset(out)


def _had(text: str) -> frozenset[str]:
    counted, bare, rest = _numbers(_clean(text))
    out = counted | bare | _words(rest)
    for run in _CJK.findall(rest):
        out |= set(run) | {run[i:i + 2] for i in range(len(run) - 1)}
    return frozenset(out)


# The points of a request (Chinese is taken in pairs of characters); and every point that a request could find in a text.
points_asked = Remembered(_asked, lambda points: 100 * len(points), 16_000_000)
points_had = Remembered(_had, lambda points: 100 * len(points), 16_000_000)


def share_of_words(text: str, category: str, offer: dict, price: float | None = None, pieces: int | None = None) -> float:
    """What share of the points of a request (beyond its category, its limit and how many) the offer has too. 1 if it has none."""
    limits = {_value(f"{x:.10f}") for x in (price, pieces if pieces != 1 else None) if x is not None}
    wanted = points_asked(text) - points_had(category.replace(":", " ").replace("-", " ")) - limits
    return len(wanted & points_had(offer_text(offer))) / len(wanted) if wanted else 1.0


__all__ = ["ENOUGH_WORDS", "LONGEST", "asks_more", "points_asked", "points_had", "same_name", "share_of_words"]
