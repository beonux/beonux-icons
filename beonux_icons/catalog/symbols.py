"""Symbols for apps and websites: menus, commerce, charts, version control.

The first batch of meanings the reference themes draw and beonux did not
(the gap audit's P1 list), and the Design System's ``agent`` Symbol.
Where beonux already drew the meaning, the entry points at that glyph
(AGENTS.md rule 7): ``chart-bar`` is the chart document's mark, ``code``
the Editor's brackets, ``branch`` the gitg graph. ``document-export``,
``keyboard-brightness``, ``checkbox-checked`` and ``send-to`` are the
actions catalogue's (v0.0.2); this file only adds names they answer.

Every name a meaning answers in the reference themes is an alias here
(names only). Folder and colour-named variants are left for the folder
work, and names that mean something narrower are left for their own
drawing.
"""

from ..glyphs import apps_tools as T
from ..glyphs import core
from ..glyphs import mimetypes as M
from ..glyphs import symbols_family as F
from ..glyphs import symbols_web as W
from .spec import Icon, status, symbol

_ACTIONS: dict[str, tuple] = {
    # name: (glyph, title, rtl)
    "open-menu": (W.OPEN_MENU, "Menu", False),
    "heart": (W.HEART, "Like", False),
    "cart": (W.CART, "Cart", False),
    "payment-card": (W.PAYMENT_CARD, "Payment card", False),
    "chart-bar": (M.CHART, "Bar chart", False),
    "chart-line": (W.CHART_LINE, "Line chart", False),
    "code": (core.EDITOR, "Code", False),
    "cloud": (W.CLOUD, "Cloud", False),
    "chat": (W.CHAT, "Chat", False),
    "flag": (W.FLAG, "Flag", False),
    "language": (W.LANGUAGE, "Language", False),
    "branch": (T.GIT, "Branch", False),
    "commit": (W.COMMIT, "Commit", False),
    "merge": (W.MERGE, "Merge", False),
    "pull-request": (W.PULL_REQUEST, "Pull request", False),
    "fork": (W.FORK, "Fork", False),
    "document-import": (W.DOCUMENT_IMPORT, "Import", True),
    "checkbox": (W.CHECKBOX, "Checkbox", False),
    "checkbox-mixed": (W.CHECKBOX_MIXED, "Checkbox, mixed", False),
    "radio": (W.RADIO, "Option", False),
    "radio-checked": (W.RADIO_CHECKED, "Option, chosen", False),
    "radio-mixed": (W.RADIO_MIXED, "Option, mixed", False),
    # the web family's first batch (beonux_icons.family.batch01): its P0 meanings
    "activity": (F.ACTIVITY, "Activity", False),
    "arrow-left-right": (F.ARROW_LEFT_RIGHT, "Transfer", False),
    "audio-lines": (F.AUDIO_LINES, "Audio", False),
    "banknote": (F.BANKNOTE, "Banknote", False),
    "feather": (F.FEATHER, "Feather", False),
    "files": (F.FILES, "Files", False),
    "lightbulb": (F.LIGHTBULB, "Idea", False),
    "list-checks": (F.LIST_CHECKS, "Checklist", False),
    "monitor-smartphone": (F.MONITOR_SMARTPHONE, "Responsive", False),
    "search-check": (F.SEARCH_CHECK, "Verified search", False),
    "store": (F.STORE, "Store", False),
    "building": (F.BUILDING, "Organisation", False),
    "thumbs-up": (F.THUMBS_UP, "Helpful", False),
    "thumbs-down": (F.THUMBS_DOWN, "Not helpful", False),
    "wrench": (F.WRENCH, "Configure", False),
    "helmet": (F.HELMET, "Helmet", False),
    # batches 2 and 3 (family.batch02, family.batch03): their new drawings
    "file-text": (F.FILE_TEXT, "Text file", False),
    "shield": (F.SHIELD, "Shield", False),
    "bank": (F.BANK, "Bank", False),
    "zap": (F.BOLT, "Instant", False),
    "bicycle": (F.BICYCLE, "Bicycle", False),
    "currency-exchange": (F.CURRENCY_EXCHANGE, "Currency exchange", False),
    "webhook": (F.WEBHOOK, "Webhook", False),
    "briefcase": (F.BRIEFCASE, "Briefcase", False),
    "medical-cross": (F.MEDICAL_CROSS, "Medical", False),
    "factory": (F.FACTORY, "Factory", False),
    "handshake": (F.HANDSHAKE, "Partnership", False),
    "chart-pie": (F.CHART_PIE, "Pie chart", False),
    "leaf": (F.LEAF, "Leaf", False),
    "whistle": (F.WHISTLE, "Whistle", False),
    "runner": (F.RUNNER, "Running", False),
    "boxing-glove": (F.BOXING_GLOVE, "Boxing", False),
    "dice": (F.DICE, "Dice", False),
    "folder-tree": (F.FOLDER_TREE, "Folder tree", False),
    # batch 4 (family.batch04): the meanings the site themes asked for
    "ticket": (F.TICKET, "Ticket", False),
    "vinyl": (F.VINYL, "Vinyl record", False),
    "receipt": (F.RECEIPT, "Receipt", False),
    "currency-gbp": (F.CURRENCY_GBP, "Pound sterling", False),
    "pencil": (F.PENCIL, "Edit", False),
    # batch 5 (family.batch05): the meanings the academic site theme asked for
    "file": (F.FILE, "File", False),
    "scale": (F.SCALE, "Scale", False),
    "quote": (F.QUOTE, "Quote", False),
    "gauge": (F.GAUGE, "Gauge", False),
}

ENTRIES: dict[str, dict[str, Icon]] = {
    "actions": {name: symbol(glyph, title, rtl=rtl) for name, (glyph, title, rtl) in _ACTIONS.items()},
    "status": {
        "process-completed": status(W.PROCESS_COMPLETED, "status-ok", "Completed"),
        "agent": symbol(W.AGENT, "Agent"),
    },
}

# canonical: the names it also answers (reference themes, names only)
_ANSWERS = {
    "actions": """
        open-menu: menu application-menu hamburger-menu show-menu misc-menu ui-menu canvasmenu
        cart: shopping-cart
        payment-card: credit-card account-types-credit-card view-financial-account-credit-card
        chart-bar: bar histogram view-statistics view-media-chart office-chart-bar office-chart-bar-percentage
            office-chart-bar-stacked view-object-histogram-linear view-object-histogram-logarithmic
        chart-line: office-chart-line office-chart-line-forecast office-chart-line-percentage office-chart-line-stacked
        code: format-text-code code-block verbatim stock_text-monospaced completion-snippet
        cloud: cloudstatus
        chat: chat-message-new internet-chat messaging sms view-conversation-balloon im-irc im-local-xmpp
            applications-chat-panel tray-new-im
        flag: edit-flag emblem-flag flag-filled flag-outline-thick flag-outline-thin milestone
        language: languages language-chooser set-language translate translations system-component-language
        branch: vcs-branch
        commit: vcs-commit svn-commit
        merge: vcs-merge
        pull-request: vcs-merge-request
        fork: activity-fork state-fork
        document-export: export document-export-table
        document-import: import albumfolder-importdir albumfolder-importimages
        checkbox-mixed: check-mixed
        radio: ornament-dot-unchecked choice-round
        radio-checked: ornament-dot-checked
        pan-up: chevron-up
        pan-down: chevron-down
        pan-start: chevron-left
        pan-end: chevron-right
        window-close: close cross dialog-close tab-close
        mark-location: map-marker
        keyboard-brightness: input-keyboard-brightness notification-keyboard-brightness keyboard-brightness-high
            keyboard-brightness-medium
    """,
    "status": """
        process-completed: check-round-outline checked-completed task-complete test-pass answer-correct state-ok
            data-success
        weather-clear-night: dark-mode
        weather-clear: light-mode
    """,
    "mimetypes": """
        internet-feed: rss feed
    """,
}


def _parse(text: str) -> dict[str, str]:
    """``target: alias alias`` lines (continued by indentation) -> {alias: target}."""
    out: dict[str, str] = {}
    target = ""
    for raw in text.strip().splitlines():
        line = raw.strip()
        if ":" in line.split()[0]:
            target, line = line.split(":", 1)
        out.update(dict.fromkeys(line.split(), target))
    return out


ALIASES: dict[str, dict[str, str]] = {ctx: _parse(text) for ctx, text in _ANSWERS.items()}
