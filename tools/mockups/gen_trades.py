# Builds the music-lessons and house-cleaning versions of three site screenshots
# (job screen with its reminder, paid invoice, Messages list) from the JobLock
# app's production markup (branch `production`, 94baef7) with made-up demo data.
# Class names and words come from the components named above each screen; the
# trade words (lesson/student, cleaning/client) come from src/lib/trades/profiles.
# Staging can't send or store texts, so these are built the same way as gen.py.
from pathlib import Path

OUT = Path(__file__).parent / 'screens'
OUT.mkdir(exist_ok=True)

BELL = ('<button class="relative flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-gray-300" aria-label="Notifications">'
        '<svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M10 21h4" /></svg></button>')

# FeedbackButton.tsx + FAB.tsx (floating-action-hierarchy.css). Not on job screens.
FLOATING = ('<button data-testid="feedback-floating-button" class="fixed right-0 top-1/2 z-40 flex min-w-[48px] min-h-[48px] items-center justify-center rounded-l-md border border-gray-300 bg-white px-1 py-2 text-xs text-gray-700 shadow-sm [writing-mode:vertical-rl]" '
            '>Feedback</button>'
            '<button class="theme-floating-action fixed bottom-[calc(var(--joblock-nav-height,64px)+16px)] right-4 z-40 flex h-[56px] w-[56px] items-center justify-center rounded-[6px] text-2xl" '
            'aria-label="Quick actions">+</button>')

TRADES = {
    'music': {
        'business': 'Maple Street Piano Studio', 'prefix': 'MSPS',
        'Job': 'Lesson', 'job': 'lesson', 'Jobs': 'Lessons', 'Customer': 'Student', 'Customers': 'Students',
        'jobIcon': '🎵', 'estimates': False,
        'job_screen': {
            'name': 'Lily Chen', 'service': '30-Minute Lesson', 'status': 'scheduled', 'number': '018',
            'series': 'Repeats every week · lesson 6 of 14 · ends Jan 14',
            'when': 'Thu, Dec 10 · 4:00 PM', 'address': None,
            'reminder': 'Reminder: Maple Street Piano Studio is scheduled for 30-Minute Lesson tomorrow at 4pm. Reply C to confirm or R to reschedule. Appointment code: 7c2e91ab.',
        },
        'invoice': {
            'number': '0218', 'name': 'Noah Patel', 'date': 'December 3, 2026', 'paid': 'December 3, 2026', 'method': 'Venmo',
            'lines': [('30-Minute Lesson', 1, 45.00), ('Lesson book', 1, 12.50)], 'tax': None,
        },
        'threads': [
            ('Sofia Ramirez', 'Dec 9', 'Sofia has a cold. Can we move her lesson to Friday?', 1, None),
            ('Lily Chen', 'Dec 9', '', 0, 'Sent automatically · appointment reminder'),
            ('Noah Patel', 'Dec 8', 'You: Good lesson today. Keep practicing the left hand on page 12.', 0, None),
            ('Grace Kim', 'Dec 7', 'C (Confirmed)', 0, None),
        ],
    },
    'cleaning': {
        'business': 'Bright Corner Cleaning', 'prefix': 'BCC',
        'Job': 'Cleaning', 'job': 'cleaning', 'Jobs': 'Cleanings', 'Customer': 'Client', 'Customers': 'Clients',
        'jobIcon': '🧹', 'estimates': True,
        'job_screen': {
            'name': 'Janet Wilson', 'service': 'Standard Cleaning', 'status': 'scheduled', 'number': '031',
            'series': 'Repeats every 2 weeks · cleaning 4 of 7 · ends Mar 5',
            'when': 'Fri, Dec 11 · Morning (8:00 AM–12:00 PM)', 'address': '27 Birch Lane, Loveland, OH 45140',
            'reminder': 'Reminder: Bright Corner Cleaning is scheduled for Standard Cleaning tomorrow in the morning (8am-12pm). Reply C to confirm or R to reschedule. Appointment code: 3b7d0e52.',
        },
        'invoice': {
            'number': '0347', 'name': 'Paula Nguyen', 'date': 'December 4, 2026', 'paid': 'December 4, 2026', 'method': 'Card',
            'lines': [('Standard Cleaning', 1, 160.00), ('Inside Oven', 1, 40.00)], 'tax': None,
        },
        'threads': [
            ('Paula Nguyen', 'Dec 9', 'Can you do the inside of the fridge next time too?', 1, None),
            ('Janet Wilson', 'Dec 9', '', 0, 'Sent automatically · appointment reminder'),
            ('Rachel Adams', 'Dec 8', 'You: All done. I left the key under the mat like you asked.', 0, None),
            ('Steve Lawson', 'Dec 6', 'C (Confirmed)', 0, None),
        ],
    },
}


def tabbar(t, active, unread=0):
    # src/components/layout/TabBar.tsx: Jobs and Customers tabs take the trade words.
    tabs = [('Today', '☀️'), (t['Jobs'], t['jobIcon']), ('Messages', '💬'), (t['Customers'], '👥'), ('More', '⋯')]
    items = []
    for label, icon in tabs:
        on = label == active
        badge = ('<span class="absolute -top-0.5 -right-1.5 h-2 w-2 rounded-[4px] bg-red-500"></span>'
                 if label == 'Messages' and unread else '')
        bar = '<span class="absolute bottom-0 left-0 right-0 h-0.5 bg-[var(--accent-primary)]"></span>' if on else ''
        items.append(
            f'<a class="relative flex min-h-14 min-w-0 flex-1 basis-0 flex-col items-center justify-center gap-1 py-2 transition-colors {"theme-link" if on else "theme-text-helper"}">'
            f'<span class="text-xl leading-none relative inline-block">{icon}{badge}</span>'
            f'<span class="max-w-full break-words text-center text-[0.875rem] font-medium">{label}</span>{bar}</a>')
    return ('<nav aria-label="Main navigation" class="fixed bottom-0 left-0 right-0 z-40 border-t theme-border bg-[var(--bg-card)] pb-safe">'
            f'<div class="flex items-stretch">{"".join(items)}</div></nav>')


def page(name, body, title):
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>
<link rel="stylesheet" href="app.css"></head><body class="antialiased"><script>document.documentElement.classList.remove("dark")</script>{body}</body></html>'''
    (OUT / f'{name}.html').write_text(html)


def app_shell(t, content, active, unread=0, floating=False):
    # src/app/(dashboard)/layout.tsx + AppNewsHeader + TabBar
    pad = ' style="padding-right:48px"' if floating else ''
    return ('<div class="theme-page min-h-screen flex flex-col">'
            '<header class="mx-auto flex w-full max-w-2xl items-center justify-between gap-3 px-4 py-2">'
            f'<div><span class="font-semibold">JobLock</span></div>{BELL}</header>'
            f'<main class="flex-1 overflow-y-auto pb-24"{pad}>{content}</main>'
            f'{FLOATING if floating else ""}{tabbar(t, active, unread)}</div>')


def header(title):
    # src/components/layout/Header.tsx
    return (f'<div class="px-4 pt-4 pb-3"><div class="flex items-center justify-between gap-3"><div class="min-w-0">'
            f'<h1 class="text-xl font-bold text-white">{title}</h1></div></div></div>')


def job_screen(t):
    # src/app/(dashboard)/jobs/[id]/page.tsx + GoodToKnow + JobStatusFlow + RunningLate + JobMessages
    j = t['job_screen']
    address = (f'<a class="theme-link block min-h-11 break-words py-2 text-base">{j["address"]}</a>' if j['address'] else '')
    map_link = ('<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">⌖</span>Map</a>'
                if j['address'] else '')
    estimate = ('<a class="theme-link inline-flex min-h-11 items-center px-2 py-2 text-base">Estimate</a>' if t['estimates'] else '')
    return f'''<div class="mx-auto w-full min-w-0 max-w-3xl px-4 pb-8 pt-2" data-testid="job-screen">
<header class="mb-3 space-y-2">
<h1 class="theme-text-primary break-words text-2xl font-bold leading-snug">{j["name"]}</h1>
<p class="theme-text-primary break-words text-base">{j["service"]}</p>
<p class="theme-text-primary text-base capitalize">{j["status"]}</p>
<p class="theme-text-helper text-sm">{t["Job"]} #{j["number"]}</p>
<p class="theme-text-primary text-base">{j["series"]}</p>
</header>
<section aria-label="Where and when" class="theme-card mb-3 min-w-0 space-y-2 p-3">
<p class="theme-text-primary text-base">{j["when"]}</p>
{address}
<nav aria-label="{t["Customer"]} contact" class="flex flex-wrap gap-4">
<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">☎</span>Call</a>
<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">✉</span>Text</a>
{map_link}
</nav>
</section>
<div class="space-y-3">
<div class="grid grid-cols-[repeat(auto-fit,minmax(min(100%,10rem),1fr))] gap-3">
<button class="theme-primary-button w-full min-h-14 px-2 py-3 text-base font-semibold">On My Way</button>
</div>
<div class="grid grid-cols-[repeat(auto-fit,minmax(min(100%,10rem),1fr))] items-start gap-3">
<section class="space-y-2"><button type="button" class="theme-link min-h-11 py-2">Running late</button></section>
<button type="button" class="theme-link inline-flex min-h-11 items-center justify-self-start py-2 text-base">Complete {t["Job"]}</button>
</div>
<div class="grid grid-cols-[repeat(auto-fit,minmax(min(100%,10rem),1fr))] gap-3">
{estimate}
<button type="button" class="theme-link min-h-11 px-2 py-2 text-base">More <span aria-hidden="true">▾</span></button>
</div>
</div>
<section aria-label="Messages" class="theme-card my-3 min-w-0 space-y-2 p-3">
<h2 class="theme-text-primary text-base font-semibold">Messages</h2>
<p class="theme-text-helper break-words text-base">{j["reminder"]}</p>
<time class="theme-text-helper text-sm">3 hours ago</time>
<a class="theme-link flex min-h-11 items-center py-2 text-base">Open conversation</a>
</section>
</div>'''


def money(n):
    return f'${n:,.2f}'


def invoice(t):
    # src/app/(dashboard)/invoices/[id]/page.tsx (paid). No tax row when tax is 0.
    i = t['invoice']
    label = f'{t["prefix"]}-{i["number"]}'
    subtotal = sum(q * u for _, q, u in i['lines'])
    lines = ''.join(
        f'<div class="px-4 py-3 flex items-start justify-between gap-4"><div class="flex-1 min-w-0">'
        f'<p class="theme-text-primary text-sm font-medium truncate">{d}</p>'
        f'<p class="theme-text-helper-light text-xs mt-0.5">{q} × {money(u)}</p></div>'
        f'<p class="theme-text-primary text-sm font-semibold shrink-0">{money(q * u)}</p></div>'
        for d, q, u in i['lines'])
    return f'''<div class="px-4 pb-8">{header(label)}
<div class="theme-card mb-4 p-4"><div class="flex items-start justify-between mb-1"><div>
<p class="theme-text-primary font-bold text-lg">{label}</p><p class="theme-text-helper text-sm mt-0.5">{i["name"]}</p>
<p class="theme-text-helper-light text-xs mt-1">{i["date"]}</p></div>
<span class="inline-block px-3 py-1 rounded-full text-xs font-semibold capitalize bg-green-100 text-green-800">paid</span></div></div>
<div class="mb-4 rounded-[var(--radius)] border border-green-200 bg-green-50 p-4">
<p class="text-green-800 font-semibold">✓ Payment Received</p>
<p class="text-green-700 text-xs mt-1">Paid on {i["paid"]} · {i["method"]}</p>
<div class="mt-3 flex items-center justify-between border-t border-green-200 pt-3 text-sm"><span class="text-green-800">Balance</span><span class="font-bold text-green-900">$0.00</span></div></div>
<div class="theme-card mb-4 overflow-hidden">
<div class="theme-border border-b px-4 py-3"><p class="theme-text-helper text-xs font-semibold uppercase tracking-wider">Line Items</p></div>
<div class="divide-y divide-[var(--border-default)]">{lines}</div>
<div class="theme-border border-t px-4 py-3 space-y-2">
<div class="flex items-center justify-between text-sm"><span class="theme-text-helper">Subtotal</span><span class="theme-text-primary">{money(subtotal)}</span></div>
<div class="theme-border flex items-center justify-between border-t pt-2"><span class="theme-text-primary font-bold">Total</span><span class="theme-text-primary text-xl font-bold">{money(subtotal)}</span></div>
</div></div></div>'''


def inbox(t):
    # src/app/(dashboard)/messages/page.tsx + ContactInbox.tsx
    rows = []
    for name, date, preview, unread, auto in t['threads']:
        p = (f'<p class="mt-1 break-words text-base {"theme-text-primary" if unread else "theme-text-helper"}">{preview}</p>' if not auto
             else f'<p class="mt-1 break-words text-sm text-gray-600 dark:text-gray-300">{auto}</p>')
        badge = f'<span class="rounded-full bg-blue-600 px-2 py-1 text-xs font-bold text-white">{unread}</span>' if unread else ''
        rows.append(f'<li><a class="flex min-h-14 items-center gap-3 px-4 {"py-2" if auto else "py-4"}"><div class="min-w-0 flex-1"><div class="flex items-center justify-between gap-2">'
                    f'<span class="break-words {"font-bold" if unread else "font-semibold"}">{name}</span><time class="shrink-0 text-xs theme-text-helper">{date}</time></div>{p}</div>{badge}</a></li>')
    return f'<div>{header("Messages")}<ul class="divide-y theme-border" aria-label="Conversations">{"".join(rows)}</ul></div>'


for key, t in TRADES.items():
    unread = sum(r[3] for r in t['threads'])
    page(f'{key}-reminder', app_shell(t, job_screen(t), t['Jobs']), t['Job'])
    page(f'{key}-invoice-paid', app_shell(t, invoice(t), None, floating=True), 'Invoice')
    page(f'{key}-messages', app_shell(t, inbox(t), 'Messages', unread=unread, floating=True), 'Messages')
def thread():
    # src/components/messages/ContactHistory.tsx + AutomaticMessageGroup.tsx (production 1ba88f7).
    # Texts: reminder24hrTemplate and the C reply (replyPresentation) as on production; the invoice text
    # and the payment receipt as joblock PR #1057 changes them.
    # Automatic groups are shown opened (after tapping Show).
    t = TRADES['cleaning']; j = t['job_screen']
    def auto(label, when, body):
        return (f'<section class="min-w-0 break-words text-[0.8125rem] text-gray-600 dark:text-gray-300">'
                f'<button type="button" class="min-h-11 w-full py-2 text-left leading-relaxed" aria-expanded="true">Sent automatically · {label} · {when} · <span class="underline">Hide</span></button>'
                f'<ol class="ml-4 space-y-3 border-0 pl-2"><li class="whitespace-pre-wrap break-words"><p class="font-medium">{label} · <time>{when}</time> · Text</p><p>{body}</p></li></ol></section>')
    def bubble(direction, body, when, label=''):
        side = 'justify-end' if direction == 'out' else 'justify-start'
        look = 'bg-[var(--accent-primary)] text-[var(--accent-primary-text)]' if direction == 'out' else 'theme-card'
        lab = f'<strong class="text-green-800 dark:text-green-300"> {label}</strong>' if label else ''
        return (f'<article class="flex {side}"><div class="max-w-[90%] rounded-lg px-4 py-3 text-base {look}">'
                f'<p class="whitespace-pre-wrap break-words">{body}{lab}</p><p class="mt-1 text-[0.8125rem] opacity-90"><time>{when}</time></p></div></article>')
    # Wording from joblock PR #1057 (agent/customer-text-fixes), which Rohit is shipping (Dec 15).
    invoice = (f'{t["business"]}: Hi Janet, your invoice BCC-0347 for $200.00 is ready. '
               'Pay here: https://app.getjoblock.com/pay/9f4c2a7e1b6d3f80c5e2a9174d6b3c0e')
    body = f"""<div class="flex min-h-[70vh] flex-col">
<header class="space-y-2 border-b theme-border px-4 py-3"><a class="theme-link inline-flex min-h-11 items-center text-base">‹ Messages</a><div class="flex min-w-0 items-start justify-between gap-3"><div class="min-w-0"><h1 class="break-words text-2xl font-bold">{j['name']}</h1></div><a class="theme-link flex min-h-11 min-w-11 shrink-0 flex-col items-center justify-center"><span aria-hidden="true">☎</span>Call</a></div></header>
<div class="flex-1 space-y-3 px-4 py-4" aria-label="Conversation history">
{auto('appointment reminder', 'Dec 10, 9:00 AM', j['reminder'])}
{bubble('in', 'C', 'Dec 10, 9:14 AM', '(Confirmed)')}
{bubble('out', invoice, 'Dec 11, 12:05 PM')}
{auto('payment receipt', 'Dec 11, 12:31 PM', t['business'] + ': We got your payment of $200.00. Thank you.')}
</div>
<section class="border-t theme-border bg-[var(--bg-page)] p-4"><form class="space-y-2"><div class="flex items-end gap-2"><textarea aria-label="Message" placeholder="Type a message…" rows="2" class="theme-input min-w-0 flex-1 resize-none p-3 text-base"></textarea><button type="submit" disabled class="theme-primary-button min-h-11 px-4 py-3 disabled:opacity-50">Send</button></div></form></section>
</div>"""
    page('cleaning-thread', app_shell(t, body, 'Messages'), 'Janet Wilson')


thread()
print('trade screens written')
