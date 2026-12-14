# -*- coding: utf-8 -*-
"""Add one language-appropriate reference to the current Unit Tactics guide.

Works on the current Markdown at build time, without rewriting historical notes,
commander biographies, experimental data, or existing navigation links.
"""
from __future__ import annotations
import posixpath
import re

GUIDE = 'systems/unit-tactics.md'
# Key functional pages: link even when they only describe the related concept
# without using the exact name of the tactic.
TOPICS = {
    'index.md': 'overview',
    'game/overview.md': 'overview',
    'gameplay/controls.md': 'controls',
    'gameplay/modes.md': 'controls',
    'gameplay/observation.md': 'status',
    'gameplay/tactics.md': 'tactics',
    'gameplay/subscenarios.md': 'subscenarios',
    'systems/index.md': 'overview',
    'systems/ai.md': 'ai',
    'systems/flank-rear-engagement.md': 'engagement',
    'systems/morale.md': 'engagement',
    'systems/encirclement.md': 'engagement',
    'systems/unit-tactics-experiment.md': 'experiment',
    'reference/glossary.md': 'overview',
}
# Also identify related material throughout the rest of the wiki, including
# older release notes, scenarios, and experiment pages. Exclude broad historical
# uses of words like attack/retreat when they occur in a commander's biography.
JP_TERMS = re.compile(r'戦術|戦術自動調整|(?:突撃|攻撃的|通常|防御的|守備的|後退).{0,16}(?:設定|行動中|自動適用)|(?:設定|自動).{0,16}(?:突撃|後退)')
EN_TERMS = re.compile(r'\btactic(?:s|al)?\b|\b(?:unit |tactical )?stances?\b|\bautomatic(?:ally)?\s+(?:retreat|retreating|withdraw|withdrawing|withdrawal)|\b(?:charge|aggressive|normal|defensive|retreat|withdraw)\s+(?:setting|stance|tactic)\b', re.I)
JP = {
    'overview': '基本戦術の種類、戦況に応じた自動変更、武将ステータス欄に表示される戦術名と説明については{link}を参照してください。',
    'controls': '設定した戦術と実際の行動が異なる場合の表示や、「ユーザー指示」「戦術自動調整」の扱いについては{link}を参照してください。',
    'status': '右下の武将ステータス欄とポップアップに表示される戦術名、自動変更の理由、表示が重なる場合の見方については{link}を参照してください。',
    'tactics': '突撃・攻撃的・通常・防御的・後退の基本戦術と、戦況によって実際の行動が変わる場合の表示については{link}を参照してください。',
    'subscenarios': 'サブシナリオの初期戦術と戦闘中に強制されたユーザー指示の違い、戦術の自動変更時の表示については{link}を参照してください。',
    'ai': '現行の基本戦術名とステータス表示、自動変更の理由および後退中でも防御的に行動する場合については{link}を参照してください。',
    'engagement': '側面・背面接敵や兵力差によって戦術が自動変更されたときの表示と、複数の条件が重なる場合の見方については{link}を参照してください。',
    'experiment': '以下の実験条件・結果とは別に、現行の基本戦術名と実際の行動、ステータス欄の表示については{link}を参照してください。',
    'experiment_bottom': '実験で使用した戦術と区別して、現行の基本戦術名や自動変更時の表示を確認するには{link}を参照してください。',
    'history': '現在の基本戦術名、戦術の自動変更およびステータス欄の表示については{link}を参照してください。',
    'scenario': 'シナリオで設定された戦術と、戦況により自動変更された実際の行動・表示については{link}を参照してください。',
}
EN = {
    'overview': 'See {link} for the basic tactical stances, automatic changes during battle, and the meaning of tactical annotations in the commander status display.',
    'controls': 'See {link} for how differences between assigned tactics and actual behavior are displayed, and how the user order annotation and Automatic Tactic Adjustment are handled.',
    'status': 'See {link} for the tactics field in the bottom-right status panel and pop-up, including automatic changes and overlapping annotations.',
    'tactics': 'See {link} for the five basic stances (Charge, Aggressive, Normal, Defensive, and Withdraw) and how changes in actual behavior are displayed.',
    'subscenarios': 'See {link} for the distinction between initial sub-scenario tactics and enforced user commands during battle, and how automatic changes are displayed.',
    'ai': 'See {link} for the current tactical labels, automatic changes, and situations in which a unit assigned Withdraw acts defensively.',
    'engagement': 'See {link} for how automatic tactical changes due to flank or rear engagement and troop disparity are displayed, including overlapping conditions.',
    'experiment': 'For current tactical labels, actual behavior, and status display annotations, as distinct from the experiment conditions and results below, see {link}.',
    'experiment_bottom': 'For current tactical labels and the display of automatic changes, as distinct from the stances used in these experiments, see {link}.',
    'history': 'For the current basic tactical labels, automatic tactical changes, and status display annotations, see {link}.',
    'scenario': 'See {link} for the distinction between the tactical stance set by a scenario and actual behavior or annotations resulting from automatic changes during battle.',
}


def _is_related(path, text, en):
    if path in TOPICS:
        return True
    if path.startswith(('reference/tweets', 'reference/media', 'reference/gallery', 'privacy', 'x-post')):
        return False
    if path.startswith('commanders/'):
        # The game data and gameplay characteristics can be relevant; personal
        # history and reconstructed personality are not a game tactics guide.
        text = re.split(r'^##\s+(?:簡単な経歴|人となり|人物とその背景|Brief Career|Character and Reputation|The Person and Their Background)\s*$', text, maxsplit=1, flags=re.M)[0]
    # Do not count navigation language links alone as a tactical reference.
    text = re.sub(r'^\[(?:English version|日本語版)\]\([^\n]*\)\s*$', '', text, flags=re.M)
    text = re.sub(r'(?ms)^```.*?^```[^\n]*', '', text)
    return bool((EN_TERMS if en else JP_TERMS).search(text))


def _intro_position(markdown):
    # Keep the page title and existing language switch at the top.
    lines = markdown.splitlines(keepends=True)
    i = next((i+1 for i, line in enumerate(lines) if re.match(r'^#\s+', line)), None)
    if i is None:
        return 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and re.match(r'^\[(?:English version|日本語版)\]\(', lines[i]):
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
    return sum(map(len, lines[:i]))


# Current functional documentation uses the confirmed in-game tactic labels.
# Keep old release notes, experiment descriptions, and historical biographies intact.
CURRENT_LABEL_PAGES = {
    'gameplay/tactics.md', 'gameplay/controls.md', 'gameplay/subscenarios.md',
    'systems/ai.md', 'systems/flank-rear-engagement.md',
}


def _normalize_current_labels(path, markdown, en):
    if path not in CURRENT_LABEL_PAGES:
        return markdown
    if en:
        # Capitalized Retreat in stance lists/tables denotes the UI label.
        # Descriptive prose may still use the ordinary verb/noun retreat.
        markdown = re.sub(r'(Charge, Aggressive, Normal, Defensive, (?:or )?)Retreat\b', r'\1Withdraw', markdown)
        markdown = re.sub(r'(\|\s*)Retreat(\s*\|)', r'\1Withdraw\2', markdown)
        markdown = markdown.replace('initial tactical stance of the Ukita and Konishi units is Retreat',
                                    'initial tactical stance of the Ukita and Konishi units is Withdraw')
        # Keep the historical AI action name in the table's explanation.
    else:
        markdown = markdown.replace('突撃・攻撃的・通常・守備的・後退', '突撃・攻撃的・通常・防御的・後退')
        markdown = markdown.replace('| 守備的 |', '| 防御的 |').replace('| 守備的（防御的） |', '| 防御的 |')
        markdown = markdown.replace('実験資料では「守備的」に相当する戦術が「防御的」と表記されています。',
                                    '現行の戦術名は「防御的」です。')
    return markdown


def on_page_markdown(markdown, page, config, files):
    source = page.file.src_uri.replace('\\', '/')
    en = source.startswith('en/')
    path = source[3:] if en else source
    if path == GUIDE or not path.endswith('.md'):
        return markdown
    markdown = _normalize_current_labels(path, markdown, en)
    if not _is_related(path, markdown, en):
        return markdown
    target = ('en/' if en else '') + GUIDE
    rel = posixpath.relpath(target, posixpath.dirname(source) or '.')
    # Idempotent: do not duplicate a reference if already present.
    if re.search(r'\]\((?:[^\s)]+/)?unit-tactics\.md(?:#[^\s)]*)?\)', markdown):
        return markdown
    link = f'[{"Unit Tactics" if en else "部隊戦術"}]({rel})'
    topic = TOPICS.get(path)
    append = path.startswith(('updates/', 'experiments/', 'formations/', 'commanders/')) or path.endswith('unit-tactics-experiment.md')
    if topic is None:
        if path.startswith('updates/'):
            topic = 'history'
        elif path.startswith(('experiments/', 'formations/')):
            topic = 'experiment_bottom'
        elif path.startswith('scenarios/'):
            topic = 'scenario'
        else:
            topic = 'overview'
    if append and topic == 'experiment':
        topic = 'experiment_bottom'
    paragraph = (EN if en else JP)[topic].format(link=link)
    if append:
        return markdown.rstrip() + '\n\n' + paragraph + '\n'
    index = _intro_position(markdown)
    prefix, suffix = markdown[:index], markdown[index:]
    return (prefix.rstrip() + '\n\n' if prefix.strip() else '') + paragraph + '\n\n' + suffix.lstrip('\n')
