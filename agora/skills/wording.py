"""What words alone can tell, for an agent that has nothing that reads (agora/mind/reading.py is about what does).

A text has *points*: whatever in it tells one thing from another. Its words, but for those that every request is full of; single letters
("vitamin D"); its numbers with what they count ("1 TB"; a kilogram is 1,000 g, and a gram is a gram in Chinese too). So "coffee, 1 kg" asks for more than
the category coffee does, and an offer can have all the points of a request, or two of three.

That is good for finding what may be meant: what has more of the points is offered, read or shown first. It is not good enough to buy by. "A spatula for
frying pans of 28 cm" has every point of a request for such a pan, and so has "not for frying pans of 28 cm". So what somebody asks for in words of their own is
bought when a model has read that this is it, or when they say so themselves. By words it is bought only if it is called just that: the title is the request, word
for word (``same_name``). (Until v0.4 a third of the words was enough, and that was something else in four cases of ten.) What an agent orders again and again for its
own production goes by a trade name, and is bought by that: every point of it has to be there, and no "not" in either text (``says_it_all``).
"""

from __future__ import annotations

import re
from functools import lru_cache

from ..ranking.retrieval import offer_text

ENOUGH_WORDS = 1 / 3   # of a request's points, for an offer to be worth showing to who asked

# what a request is full of and says nothing about the thing ("small", "new", "low" and "with" do: they are not among these)
_PLAIN = frozenset(
    "a about also am an and any anything are around as at be best budget buy can cheap cost could dear do does find for from get give good great have having hello help "
    "hey hi i im in is it its just kind like look looking max maximum may maybe me most my need needed needs nice of on one ones or order our out please price quality really "
    "should some someone something sort than thank thanks that the them there these thing things this those to under up us very want wanted wants we which will would you your".split())
_PLAIN_CJK = "个一些的了我你要想买需给和与在是请找帮点份件最好吗呢这那及或再又谢先就很元"
_WORD, _LETTER = re.compile(r"[a-z][a-z0-9]+"), re.compile(r"(?<![a-z0-9'’])[b-hj-z](?![a-z0-9'’])")
_CJK = re.compile(r"[\u4e00-\u9fff]+")
_BETWEEN = re.compile(f"以内|以下|左右|不超过|有没有|[一二两三四五六七八九十]+[个件包袋盒瓶本张条支只双套份台罐把部]|[{_PLAIN_CJK}]")
_BELONGS = frozenset("for from of in on at to under".split())           # plain, but a lid for a pan is not a pan for a lid
_ONE_BY_ONE = re.compile(r"\x01([0-9]+)\x02|([a-z][a-z0-9]*|[\u4e00-\u9fff])")
_NUMBER, _THOUSANDS = re.compile(r"(?<![a-z0-9.,])[0-9]{1,12}(?:[.,][0-9]{1,6})*"), re.compile(r"[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?")
_BEHIND = re.compile(r"[\s-]{0,3}([a-z]+|[\u4e00-\u9fff]{1,2}|[%\"″])")
_NOT = re.compile(r"\b(?:no|not|non|never|without|except|but|nor|neither|free|zero|less|instead|unless)\b|n't\b|\bw/o\b"
                  r"|不(?!锈)|没|无(?!线)|(?<!特)别|除|非(?!洲)|免|勿|零(?!食|件)|脱", re.I)
_MONEY = frozenset("usd sgd eur dollar dollars euro euros 元 块 美元 新币".split())
_PIECES = frozenset("x pc pcs piece pieces pack packs bag bags box boxes bottle bottles item items unit units copy copies 个 件 包 袋 盒 瓶 本 张 条 支 只 双 套 份 台 罐 把 部".split())
_UNITS = {name: (base, factor) for base, sizes in {
    "g": {"mg 毫克": 0.001, "g gr gram grams gramme grammes 克": 1, "kg kgs kilo kilos kilogram kilograms 公斤 千克": 1000, "斤": 500, "oz ounce ounces 盎司": 28.35, "lb lbs 磅": 453.6},
    "ml": {"ml 毫升": 1, "cl": 10, "dl": 100, "l liter liters litre litres 升": 1000},
    "mm": {"mm 毫米": 1, "cm centimeter centimeters centimetre centimetres 厘米 公分": 10, "m meter meters metre metres 米": 1000, "\" ″ inch inches 寸 英寸": 25.4},
    "gb": {"mb": 0.001, "gb": 1, "tb": 1000}, "w": {"w watt watts 瓦": 1, "kw 千瓦": 1000}, "v": {"v volt volts 伏": 1}, "%": {"% percent": 1},
    "min": {"min mins minute minutes 分钟": 1, "h hr hrs hour hours 小时": 60}, "people": {"person persons people 人": 1}}.items()
    for names, factor in sizes.items() for name in names.split()}


def _unit(text: str, end: int) -> tuple[str, int]:
    """What stands behind a number, if it is a unit, money or a counter: (that, where it ends)."""
    m = _BEHIND.match(text, end)
    for u in () if m is None else (m.group(1),) if m.group(1).isascii() else (m.group(1), m.group(1)[0]):
        if u in _UNITS or u in _MONEY or u in _PIECES:
            return u, m.start(1) + len(u)
    return "", end


def _value(x: str) -> str:
    x = x.replace(",", "") if _THOUSANDS.fullmatch(x) else x.replace(",", ".")
    return f"{float(x):.10g}" if x.count(".") < 2 else x           # (else it is a version, or a date)


def _numbers(text: str, price: float | None, pieces: int | None) -> tuple[list[str], set[str], str]:
    """(the numbers with what they count, the bare numbers, the text with a mark in the place of each). Left out are the ``price`` that is the
    limit and how many ``pieces`` are wanted."""
    counted, bare, rest, at = [], set(), [], 0
    text = text.replace("\x01", " ")
    for m in _NUMBER.finditer(text):
        x, (of, end) = _value(m.group()), _unit(text, m.end())
        rest.append(text[at:m.start()])
        at = end
        if (price is not None and x == f"{price:.10g}" and of not in _UNITS and of not in _PIECES) or (pieces is not None and x == str(pieces) and of not in _UNITS):
            continue
        bare.add(x)
        rest.append(f"\x01{len(counted)}\x02")
        counted.append(f"{float(x) * _UNITS[of][1]:.6g} {_UNITS[of][0]}" if of in _UNITS and x.count(".") < 2 else x)
    return counted, bare, " ".join([*rest, text[at:]])


def _words(rest: str) -> set[str]:
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in _WORD.findall(rest) if w not in _PLAIN} | set(_LETTER.findall(rest))


@lru_cache(maxsize=20_000)
def points_asked(text: str, price: float | None = None, pieces: int | None = None) -> frozenset[str]:
    """The points of a request. (Chinese is taken in pairs of characters.)"""
    counted, _, rest = _numbers(text.lower(), price, pieces)
    out = set(counted) | _words(rest)
    for run in _CJK.findall(rest):
        for part in _BETWEEN.split(run):
            out |= {part[i:i + 2] for i in range(len(part) - 1)} if len(part) > 1 else {part} - {""}
    return frozenset(out)


@lru_cache(maxsize=20_000)
def points_had(text: str) -> frozenset[str]:
    """Every point that a request could find in this text."""
    counted, bare, rest = _numbers(text.lower(), None, None)
    out = {*counted, *bare} | _words(rest)
    for run in _CJK.findall(rest):
        out |= set(run) | {run[i:i + 2] for i in range(len(run) - 1)}
    return frozenset(out)


def _beyond(text: str, category: str, price: float | None, pieces: int | None) -> frozenset[str]:
    return points_asked(text, price, pieces) - points_had(category.replace(":", " ").replace("-", " "))


def asks_more(text: str, category: str, price: float | None = None, pieces: int | None = None) -> bool:
    """Does a request say more than which category it is about? (But for its limit and how many are wanted, which every request says.)"""
    return bool(_beyond(text, category, price, pieces))


def share_of_words(text: str, category: str, offer: dict, price: float | None = None, pieces: int | None = None) -> float:
    """What share of the points of a request (beyond its category) the offer has too. 1 if it has none:
    "coffee" in the category coffee is any coffee; "jasmine tea" in the category tea is not oolong."""
    wanted = _beyond(text, category, price, pieces)
    return len(wanted & points_had(offer_text(offer))) / len(wanted) if wanted else 1.0


@lru_cache(maxsize=20_000)
def _name(text: str, price: float | None, pieces: int | None) -> tuple[str, ...]:
    counted, _, rest = _numbers(text.lower(), price, pieces)
    rest = _BETWEEN.sub(" ", rest)
    words = [counted[int(m.group(1))] if m.group(1) else m.group(2) for m in _ONE_BY_ONE.finditer(rest)]
    name = [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in words if w in _BELONGS or w not in _PLAIN]
    while name and name[-1] in _BELONGS:         # ("coffee under", when the 5 has gone)
        name.pop()
    return tuple(name)


def same_name(text: str, title: str, price: float | None = None, pieces: int | None = None) -> bool:
    """Is a thing called just what was asked for, word for word (but for "I would like", the limit and how many)?"""
    return _name(text, price, pieces) == _name(title, None, None) != ()


def says_it_all(text: str, category: str, offer: dict, price: float | None = None, pieces: int | None = None) -> bool:
    """Every point of the request is in the offer, and there is no "not" in either."""
    return share_of_words(text, category, offer, price, pieces) >= 1.0 and not _NOT.search(text) and not _NOT.search(offer_text(offer))


__all__ = ["ENOUGH_WORDS", "asks_more", "points_asked", "points_had", "same_name", "says_it_all", "share_of_words"]
