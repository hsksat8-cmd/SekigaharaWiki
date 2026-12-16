# -*- coding: utf-8 -*-
"""MkDocs build-time commander data normalization (source: supplied roster)."""
from __future__ import annotations
import re

ROSTER = {'tokugawa-ieyasu': {'troops': 30000, 'expanded': False}, 'fukushima-masanori': {'troops': 6000, 'expanded': False}, 'kuroda-nagamasa': {'troops': 5400, 'expanded': False}, 'hosokawa-tadaoki': {'troops': 5000, 'expanded': False}, 'ii-naomasa': {'troops': 3600, 'expanded': False}, 'honda-tadakatsu': {'troops': 500, 'expanded': False}, 'todo-takatora': {'troops': 2500, 'expanded': False}, 'kyogoku-takatomo': {'troops': 3000, 'expanded': False}, 'asano-yoshinaga': {'troops': 6000, 'expanded': False}, 'ikeda-terumasa': {'troops': 4500, 'expanded': False}, 'yamauchi-kazutoyo': {'troops': 2400, 'expanded': False}, 'ishida-mitsunari': {'troops': 6000, 'expanded': False}, 'ukita-hideie': {'troops': 17000, 'expanded': False}, 'konishi-yukinaga': {'troops': 6000, 'expanded': False}, 'otani-yoshitsugu': {'troops': 600, 'expanded': False}, 'otani-yoshikatsu': {'troops': 2750, 'expanded': False}, 'kinoshita-yoritsugu': {'troops': 2250, 'expanded': False}, 'shimazu-yoshihiro': {'troops': 1500, 'expanded': False}, 'shima-sakon': {'troops': 1000, 'expanded': False}, 'mori-hidemoto': {'troops': 15000, 'expanded': False}, 'kikkawa-hiroie': {'troops': 3000, 'expanded': False}, 'kobayakawa-hideaki': {'troops': 15000, 'expanded': False}, 'wakizaka-yasuharu': {'troops': 1000, 'expanded': False}, 'kutsuki-mototsuna': {'troops': 600, 'expanded': False}, 'ogawa-suketada': {'troops': 2100, 'expanded': False}, 'akaza-naoyasu': {'troops': 600, 'expanded': False}, 'ankokuji-ekei': {'troops': 1800, 'expanded': False}, 'chosokabe-morichika': {'troops': 6600, 'expanded': False}, 'date-masamune': {'troops': 14100, 'expanded': True}, 'maeda-toshinaga': {'troops': 15100, 'expanded': True}, 'kato-kiyomasa': {'troops': 10000, 'expanded': True}, 'uesugi-kagekatsu': {'troops': 15600, 'expanded': True}, 'satake-yoshinobu': {'troops': 11300, 'expanded': True}, 'tachibana-muneshige': {'troops': 4500, 'expanded': True}, 'nabeshima-naoshige': {'troops': 10200, 'expanded': True}, 'niwa-nagashige': {'troops': 3250, 'expanded': True}, 'kato-yoshiaki': {'troops': 3000, 'expanded': False}, 'tanaka-yoshimasa': {'troops': 3000, 'expanded': False}, 'tsutsui-sadatsugu': {'troops': 2850, 'expanded': False}, 'terazawa-hirotaka': {'troops': 2400, 'expanded': False}, 'mogami-yoshiaki': {'troops': 7000, 'expanded': True}, 'naoe-kanetsugu': {'troops': 6000, 'expanded': True}, 'oda-hidenobu': {'troops': 4000, 'expanded': True}, 'masuda-nagamori': {'troops': 4000, 'expanded': True}, 'toda-shigemasa': {'troops': 1500, 'expanded': False}, 'hiratsuka-tamehiro': {'troops': 1500, 'expanded': False}}


# V3.1.1: arrival road for reinforcements, independent of army affiliation.
REINFORCEMENT_EAST = frozenset({
    'tokugawa-ieyasu', 'fukushima-masanori', 'ii-naomasa', 'honda-tadakatsu',
    'kyogoku-takatomo', 'tanaka-yoshimasa', 'mogami-yoshiaki', 'oda-hidenobu',
    'date-masamune', 'maeda-toshinaga', 'asano-yoshinaga', 'ikeda-terumasa',
    'yamauchi-kazutoyo', 'uesugi-kagekatsu', 'satake-yoshinobu', 'naoe-kanetsugu',
})
REINFORCEMENT_WEST = frozenset({
    'kuroda-nagamasa', 'hosokawa-tadaoki', 'todo-takatora', 'ishida-mitsunari',
    'ukita-hideie', 'konishi-yukinaga', 'otani-yoshitsugu', 'otani-yoshikatsu',
    'kinoshita-yoritsugu', 'shimazu-yoshihiro', 'shima-sakon', 'mori-hidemoto',
    'kikkawa-hiroie', 'kobayakawa-hideaki', 'wakizaka-yasuharu', 'kutsuki-mototsuna',
    'ogawa-suketada', 'akaza-naoyasu', 'ankokuji-ekei', 'kato-yoshiaki',
    'tsutsui-sadatsugu', 'terazawa-hirotaka', 'masuda-nagamori', 'kato-kiyomasa',
    'chosokabe-morichika', 'tachibana-muneshige', 'nabeshima-naoshige', 'niwa-nagashige',
})


def _add_reinforcement_direction(markdown, path, en):
    profile = re.fullmatch(r'(?:en/)?commanders/(eastern|western|user)/([a-z0-9-]+)\.md', path)
    if not profile:
        return markdown
    category, slug = profile.groups()
    if category == 'user':
        if slug not in {'user-commander-1', 'user-commander-2', 'user-commander-3'}:
            return markdown
        value = ('East or West (selectable; defaults to the assigned army’s side)' if en
                 else '東・西から選択（未指定時は東軍なら東、西軍なら西）')
    elif slug in REINFORCEMENT_EAST:
        value = 'East' if en else '東'
    elif slug in REINFORCEMENT_WEST:
        value = 'West' if en else '西'
    else:
        return markdown
    label = 'Reinforcement arrival direction' if en else '増援時の到着方向'
    row = f'    <tr><td>{label}</td><td>{value}</td></tr>\n'
    # Restrict insertion to the in-game stats table; leave other content intact.
    stats = re.search(r'(<div\b[^>]*class="commander-stats"[^>]*>.*?<tbody\b[^>]*>)(.*?)(</tbody>)', markdown, re.S)
    if not stats:
        return markdown
    body = stats.group(2)
    # Idempotent: remove any existing row of this field before appending it last.
    body = re.sub(r'[ \t]*<tr>\s*<td>\s*' + re.escape(label) + r'\s*</td>\s*<td>.*?</td>\s*</tr>[ \t]*\n?', '', body, flags=re.S)
    closing_indent = re.search(r'[ \t]*$', body).group(0)
    body = body[:-len(closing_indent)] if closing_indent else body
    if not body.endswith('\n'):
        body += '\n'
    return markdown[:stats.start(2)] + body + row + closing_indent + markdown[stats.end(2):]


def on_page_markdown(markdown, page, config, files):
    path = page.file.src_uri.replace('\\', '/')
    en = path.startswith('en/')
    match = re.fullmatch(r'(?:en/)?commanders/(?:eastern|western)/([a-z0-9-]+)\.md', path)
    if match:
        slug = match.group(1)
        # New profiles already use the correct stat label; preserve approved biography wording.
        if slug not in {'kato-yoshiaki', 'tanaka-yoshimasa', 'tsutsui-sadatsugu', 'terazawa-hirotaka', 'mogami-yoshiaki', 'naoe-kanetsugu', 'oda-hidenobu', 'masuda-nagamori'}:
            markdown = markdown.replace('統率', '規律').replace('Leadership', 'Discipline')
        if slug in ROSTER:
            info = ROSTER[slug]
            value = f"{info['troops']:,}"
            key = 'Troops' if en else '兵数'
            regex = r'(<tr><td>' + re.escape(key) + r'</td><td>)[^<]*(</td></tr>)'
            markdown = re.sub(regex, lambda m:m.group(1)+value+m.group(2),markdown,count=1)
            cat_key = 'Category' if en else '区分'
            cat_val = ('Additional commander for Fictional Grand Battle scenarios' if info['expanded'] else 'Core Sekigahara commander') if en else ('架空大戦系追加武将' if info['expanded'] else '関ヶ原基本武将')
            cat_regex = r'(<tr><td>' + re.escape(cat_key) + r'</td><td>)[^<]*(</td></tr>)'
            markdown = re.sub(cat_regex, lambda m:m.group(1)+cat_val+m.group(2),markdown,count=1)
    elif re.fullmatch(r'(?:en/)?commanders/user/user-commander-[123]\.md', path):
        markdown = markdown.replace('統率', '規律').replace('Leadership', 'Discipline')
    return _add_reinforcement_direction(markdown, path, en)
