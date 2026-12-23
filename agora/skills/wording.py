"""What words alone can tell, for an agent that has nothing that reads (agora/mind/reading.py is about what does).

Two questions, and they are answered in two different ways.

*What may be meant?* For that a text has points: its words, but for those that every request is full of, its numbers with what they count (1 kg is 1,000 g, and a gram
is a gram in Chinese too), single letters. An offer can have two of the three points of a request (``share_of_words``), and what has more of them is
offered, read or shown first. That is a guess, and a guess is all it is for: "a spatula for frying pans of 28 cm" has every point of a request for such a pan.

*Is it surely this?* Then money is spent, so there is no guessing and no list of words that do not matter: "max" does not matter in "max 40", and it does in "iPhone 15 Pro Max".
A thing is what was asked for if its title is the request, letter by letter and sign by sign (``same_name``). And a request is for a category, any of it, if it
says the name of the category and nothing else (``asks_more``). All that is taken off a request before it is compared are a polite beginning and a polite end, how many
are wanted and up to what price. Whatever is not one of these two is read by a model, if the agent has one, or put before its principal.

What an agent orders again and again for its own production goes by a trade name, and is bought by that: every point of it has to be there, and no "not" in either
text (``says_it_all``).
"""

from __future__ import annotations

import re
import unicodedata
from functools import lru_cache

from ..ranking.retrieval import offer_text

ENOUGH_WORDS = 1 / 3   # of a request's points, for an offer to be worth showing to who asked
LONGEST = 2_000        # characters of a text that are looked at. (Texts are strangers', and everything else waits while one is looked at)


def _clean(text: str) -> str:
    """As texts are compared: full-width letters and digits as others write them, small letters, single spaces. Signs stay, C++ is not C."""
    return " ".join(unicodedata.normalize("NFKC", text[:LONGEST]).casefold()[:2 * LONGEST].split())


# ------------------------------------------------------------------------------------------------ is it surely this

_BEGINNING = re.compile(
    r"(?:(?:hi|hello|hey|please)[,!. ]+)*"
    r"(?:(?:i|we) (?:need|want|would like|am looking for|are looking for)|(?:i['’]d|we['’]d) like|(?:i['’]m|we['’]re) looking for|looking for|need|want|please find me|find me|buy me|buy)"
    r"(?: to (?:buy|have|get))? (?:(?:a|an|some) )?")
_BEGINNING_CJK = re.compile(r"(?:你好[,，!！。 ]*)?(?:请|麻烦)?(?:帮我|替我|给我)?(?:我想要|我想买|我要买|我需要|想要买|想要|想买|要买|需要|求购|找|买)"
                            r"(?:一?[些点]|一[个件本台双条把瓶盒包袋张支部份块])? ?")
_ENDING = re.compile(r"[,;]? (?:please|thanks|thank you|asap)[.! ]*$|[,，;；。]? ?(?:谢谢|多谢)[.!。！ ]*$")
_MONEY = r"(?:usd|sgd|eur|dollars?|euros?|元|块钱|块|美元|新币)"
_LIMIT = re.compile(r"(?:[,;，；] ?(?:max\.?|maximum) |[,;，；]? ?(?:for )?(?:under|below|up to|at most|less than|no more than|not more than|<=?|≤|不超过|最多|低于)? ?)(?:s?\$|€|£|¥)? ?"
                    r"([0-9][0-9.,]{0,12}) ?" + _MONEY + r"? ?(?:以内|以下|之内)?$")          # ("AirPods Max $40" is not "AirPods" for at most 40)
_SAYS_LIMIT = re.compile(r"max|under|below|up to|at most|less than|more than|[<≤$€£¥]|不超过|最多|低于|以内|以下|之内|" + _MONEY)
_PIECES = re.compile(r"([0-9]{1,6}) ?(?:x |(?:bags?|boxes|box|packs?|bottles?|pieces?|pcs|pairs?|cans?|jars?) of |[个件本台双条把瓶盒包袋张支部份块]的?)")
_AROUND = " .,;!?，。；！？"


def _value(x: str) -> str:
    """A number as it is compared: 1,000 is 1000 and 1.50 is 1.5. What has more than one point is a version or a date, and stays as it is."""
    x = x.replace(",", "") if _THOUSANDS.fullmatch(x) else x.replace(",", ".")
    whole, _, rest = x.partition(".")
    return x if "." in rest else ".".join(p for p in (whole.lstrip("0") or "0", rest.rstrip("0")) if p)


@lru_cache(maxsize=20_000)
def _names(text: str, price: float | None, pieces: int | None) -> tuple[str, ...]:
    """What a request asks for by name: as it stands, and without a polite beginning and end, how many and the limit. Nothing if it is longer than names are."""
    whole = _clean(text)
    x = _ENDING.sub("", whole)
    if price is not None and (m := _LIMIT.search(x)) is not None and _SAYS_LIMIT.search(m.group()) and _value(m.group(1).rstrip(".,")) == _value(f"{price:.10f}"):
        x = _ENDING.sub("", x[:m.start()])
    begins = _BEGINNING.match(x) or _BEGINNING_CJK.match(x)
    x = x[begins.end():] if begins else x
    if pieces is not None and (m := _PIECES.match(x)) is not None and m.group(1) == str(pieces):
        x = x[m.end():]
    return tuple(dict.fromkeys(n for n in (whole.strip(_AROUND), x.strip(_AROUND)) if n)) if len(text) <= LONGEST else ()


def same_name(text: str, title: str, price: float | None = None, pieces: int | None = None) -> bool:
    """Is a thing called just what was asked for?"""
    return len(title) <= LONGEST and _clean(title).strip(_AROUND) in _names(text, price, pieces)


def asks_more(text: str, category: str, price: float | None = None, pieces: int | None = None) -> bool:
    """Does a request say anything but which category it is about (and up to what price, and how many)?"""
    if not text.strip():
        return False
    name = _clean(category.replace(":", " ").replace("-", " ").replace("_", " "))
    return not {name, name + "s", name.removesuffix("s")} & set(_names(text, price, pieces))


# ------------------------------------------------------------------------------------------------ what may be meant

# what a request is full of and says nothing about the thing. (A mistake here makes a guess worse, and nothing else)
_PLAIN = frozenset("an and any are be buy can could do does find for from get give have help hello hi in is looking me my need needed needs of on or our please search "
                   "searching some thank thanks that the this to under want wanted wants we would you your".split())
_PLAIN_CJK = "个一些的了我你要想买需给和与在是请找帮份件吗呢这那或谢元"
_WORD, _LETTER = re.compile(r"[^\W\d_][^\W_]+"), re.compile(r"(?<![\w'’])(?:[b-hj-z](?:\+\+|#)?|[ai](?! [a-z]))(?![\w'’])")
_CJK, _BETWEEN = re.compile(r"[\u4e00-\u9fff]+"), re.compile(f"[{_PLAIN_CJK}]")
_NUMBER, _THOUSANDS = re.compile(r"(?<![\w.,])[0-9]+(?:[.,][0-9]+)*"), re.compile(r"[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?")
_BEHIND = re.compile(r"[\s-]{0,3}([a-z]+|[\u4e00-\u9fff]{1,2}|[%\"″])")
_NOT = re.compile(r"\b(?:no|not|non|never|without|except|but|nor|neither|free|zero|less|instead|unless)\b|n['’]t\b|\bw/o\b"
                  r"|不(?!锈)|没|无(?!线)|(?<!特)别|除|非(?!洲)|免|勿|零(?!食|件)|脱", re.I)
_SIGNS = re.compile(r"[^\w\s.,;:!?'’\"()/&-]")
_UNITS = {name: (base, factor) for base, sizes in {
    "g": {"mg 毫克": 0.001, "g gr gram grams gramme grammes 克": 1, "kg kgs kilo kilos kilogram kilograms 公斤 千克": 1000, "斤": 500, "oz ounce ounces 盎司": 28.35, "lb lbs 磅": 453.6},
    "ml": {"ml 毫升": 1, "cl": 10, "dl": 100, "l liter liters litre litres 升": 1000},
    "mm": {"mm 毫米": 1, "cm centimeter centimeters centimetre centimetres 厘米 公分": 10, "m meter meters metre metres 米": 1000, "\" ″ inch inches 寸 英寸": 25.4},
    "gb": {"mb": 0.001, "gb": 1, "tb": 1000}, "w": {"w watt watts 瓦": 1, "kw 千瓦": 1000}, "v": {"v volt volts 伏": 1}, "%": {"% percent": 1},
    "min": {"min mins minute minutes 分钟": 1, "h hr hrs hour hours 小时": 60}, "people": {"person persons people 人": 1}}.items()
    for names, factor in sizes.items() for name in names.split()}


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


@lru_cache(maxsize=20_000)
def points_asked(text: str) -> frozenset[str]:
    """The points of a request. (Chinese is taken in pairs of characters.)"""
    counted, _, rest = _numbers(_clean(text))
    out = counted | _words(rest)
    for run in _CJK.findall(rest):
        for part in _BETWEEN.split(run):
            out |= {part[i:i + 2] for i in range(len(part) - 1)} if len(part) > 1 else {part} - {""}
    return frozenset(out)


@lru_cache(maxsize=20_000)
def points_had(text: str) -> frozenset[str]:
    """Every point that a request could find in this text."""
    counted, bare, rest = _numbers(_clean(text))
    out = counted | bare | _words(rest)
    for run in _CJK.findall(rest):
        out |= set(run) | {run[i:i + 2] for i in range(len(run) - 1)}
    return frozenset(out)


def share_of_words(text: str, category: str, offer: dict, price: float | None = None, pieces: int | None = None) -> float:
    """What share of the points of a request (beyond its category, its limit and how many) the offer has too. 1 if it has none."""
    asks = (_names(text, price, pieces) or (text,))[-1]
    wanted = points_asked(asks) - points_had(category.replace(":", " ").replace("-", " "))
    return len(wanted & points_had(offer_text(offer))) / len(wanted) if wanted else 1.0


def says_it_all(text: str, category: str, offer: dict, price: float | None = None, pieces: int | None = None) -> bool:
    """Every point of the request is in the offer, every sign too, and there is no "not" in either."""
    has = offer_text(offer)
    return (len(text) <= LONGEST and share_of_words(text, category, offer, price, pieces) >= 1.0 and not _NOT.search(text) and not _NOT.search(has)
            and all(w in _clean(has) for w in (_names(text, price, pieces) or ("",))[-1].split() if _SIGNS.search(w)))


__all__ = ["ENOUGH_WORDS", "LONGEST", "asks_more", "points_asked", "points_had", "same_name", "says_it_all", "share_of_words"]
