# Builds phone-size mockups of JobLock screens from the production markup
# (branch `production`, 1afb5b1). Class names and words are copied from the
# components named above each screen; only the data is made up.
from pathlib import Path

OUT = Path(__file__).parent / 'screens'

BELL = ('<button class="relative flex h-11 w-11 shrink-0 items-center justify-center rounded-full border border-gray-300" aria-label="Notifications">'
        '<svg class="h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M10 21h4" /></svg></button>')

def tabbar(tabs, active, unread=0):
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
    return ('<nav class="fixed bottom-0 left-0 right-0 z-40 border-t theme-border bg-[var(--bg-card)] pb-safe">'
            f'<div class="flex items-stretch">{"".join(items)}</div></nav>')

OWNER_TABS = [('Today', '☀️'), ('Jobs', '🔧'), ('Messages', '💬'), ('Customers', '👥'), ('More', '⋯')]
GC_TABS = [('Dashboard', '📋'), ('Estimates', '📄'), ('Invoices', '🧾'), ('Messages', '💬'), ('Settings', '⚙️')]

def page(name, body, title):
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>
<link rel="stylesheet" href="app.css"></head><body class="antialiased"><script>document.documentElement.classList.remove("dark")</script>{body}</body></html>'''
    (OUT / f'{name}.html').write_text(html)

# FeedbackButton.tsx + FAB.tsx, styled by floating-action-hierarchy.css. The app
# shows them everywhere except job screens, message threads, More/Settings and Books,
# and pads <main> 48px on the right when the Feedback tab is there.
FLOATING = ('<button data-testid="feedback-floating-button" class="fixed right-0 top-1/2 z-40 flex min-w-[48px] min-h-[48px] items-center justify-center rounded-l-md border border-gray-300 bg-white px-1 py-2 text-xs text-gray-700 shadow-sm [writing-mode:vertical-rl]" '
            '>Feedback</button>'
            '<button class="theme-floating-action fixed bottom-[calc(var(--joblock-nav-height,64px)+16px)] right-4 z-40 flex h-[56px] w-[56px] items-center justify-center rounded-[6px] text-2xl" '
            'aria-label="Quick actions">+</button>')

def app_shell(content, active, unread=0, floating=False):
    # src/app/(dashboard)/layout.tsx + AppNewsHeader (non-home) + TabBar
    pad = ' style="padding-right:48px"' if floating else ''
    return ('<div class="theme-page min-h-screen flex flex-col">'
            '<header class="mx-auto flex w-full max-w-2xl items-center justify-between gap-3 px-4 py-2">'
            f'<div><span class="font-semibold">JobLock</span></div>{BELL}</header>'
            f'<main class="flex-1 overflow-y-auto pb-24"{pad}>{content}</main>'
            f'{FLOATING if floating else ""}{tabbar(OWNER_TABS, active, unread)}</div>')

# 1. Job screen, scheduled — src/app/(dashboard)/jobs/[id]/page.tsx + JobStatusFlow + RunningLate
job = '''<div class="mx-auto w-full min-w-0 max-w-3xl px-4 pb-8 pt-2">
<header class="mb-3 space-y-2">
<h1 class="theme-text-primary break-words text-2xl font-bold leading-snug">Linda Park</h1>
<p class="theme-text-primary break-words text-base">AC tune-up</p>
<p class="theme-text-primary text-base capitalize">confirmed</p>
<p class="theme-text-helper text-sm">Job #042</p>
<p class="theme-text-helper text-base">Customer confirmed ✓</p>
</header>
<section aria-label="Where and when" class="theme-card mb-3 min-w-0 space-y-2 p-3">
<p class="theme-text-primary text-base">Tue, Nov 3 · Morning (8:00 AM–12:00 PM)</p>
<a class="theme-link block min-h-11 break-words py-2 text-base">412 Elm Street, Mason, OH 45040</a>
<nav aria-label="Customer contact" class="flex flex-wrap gap-4">
<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">☎</span>Call</a>
<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">✉</span>Text</a>
<a class="theme-link flex min-h-11 min-w-11 flex-col items-center py-2 text-base"><span aria-hidden="true">⌖</span>Map</a>
</nav>
</section>
<div class="space-y-3">
<div class="grid grid-cols-[repeat(auto-fit,minmax(min(100%,10rem),1fr))] gap-3">
<button class="theme-primary-button w-full min-h-14 px-2 py-3 text-base font-semibold">On My Way</button>
</div>
<section class="space-y-2"><button type="button" class="theme-link min-h-11 py-2">Running late</button></section>
<button type="button" class="theme-link inline-flex min-h-11 items-center py-2 text-base">Complete Job</button>
<div class="grid grid-cols-[repeat(auto-fit,minmax(min(100%,10rem),1fr))] gap-3">
<a class="theme-link inline-flex min-h-11 items-center px-2 py-2 text-base">Estimate</a>
<button type="button" class="theme-link min-h-11 px-2 py-2 text-base">More <span aria-hidden="true">▾</span></button>
</div>
</div>
<details class="theme-card my-3 p-3"><summary class="theme-link min-h-11 cursor-pointer py-3 text-base">Job notes</summary></details>
</div>'''
page('no-shows', app_shell(job, 'Jobs'), 'Job')

# 2. Conversation after a missed call — ContactHistory + AutomaticMessageGroup (expanded)
def bubble(body, when, out):
    cls = 'bg-[var(--accent-primary)] text-[var(--accent-primary-text)]' if out else 'theme-card'
    side = 'justify-end' if out else 'justify-start'
    return (f'<article class="flex {side}"><div class="max-w-[90%] rounded-lg px-4 py-3 text-base {cls}">'
            f'<p class="whitespace-pre-wrap break-words">{body}</p><p class="mt-1 text-[0.8125rem] opacity-90"><time>{when}</time></p></div></article>')

thread = '''<div class="flex min-h-[70vh] flex-col">
<header class="space-y-2 border-b theme-border px-4 py-3"><a class="theme-link inline-flex min-h-11 items-center text-base">‹ Messages</a>
<div class="flex min-w-0 items-start justify-between gap-3"><div class="min-w-0"><h1 class="break-words text-2xl font-bold">Marcus Turner</h1></div>
<a class="theme-link flex min-h-11 min-w-11 shrink-0 flex-col items-center justify-center"><span aria-hidden="true">☎</span>Call</a></div></header>
<div class="flex-1 space-y-3 px-4 py-4" aria-label="Conversation history">
<section class="min-w-0 break-words text-[0.8125rem] text-gray-600 dark:text-gray-300">
<button type="button" class="min-h-11 w-full py-2 text-left leading-relaxed">Sent automatically · missed-call text back · Nov 3, 10:42 AM · <span class="underline">Hide</span></button>
<ol class="ml-4 space-y-3 border-0 pl-2"><li class="whitespace-pre-wrap break-words">
<p class="font-medium">missed-call text back · <time>Nov 3, 10:42 AM</time> · Text</p>
<p>Hi, this is John from Davis Heating &amp; Air. Sorry we missed your call! How can we help? Reply here and we'll get back to you ASAP. Reply STOP to opt out. —John</p>
</li></ol></section>
''' + bubble("My AC stopped blowing cold this morning. Can someone come out today?", 'Nov 3, 10:44 AM', False) \
    + bubble("Yes. I can be there between 2 and 4 today. I'll text you when I'm on the way.", 'Nov 3, 10:51 AM', True) \
    + bubble('Perfect, thank you!', 'Nov 3, 10:52 AM', False) + '''
</div>
<section class="border-t theme-border bg-[var(--bg-page)] p-4"><form class="space-y-2">
<div class="flex items-end gap-2"><textarea aria-label="Message" placeholder="Type a message…" rows="2" class="theme-input min-w-0 flex-1 resize-none p-3 text-base"></textarea>
<button type="submit" disabled class="theme-primary-button min-h-11 px-4 py-3 disabled:opacity-50">Send</button></div></form></section>
</div>'''
page('missed-calls', app_shell(thread, 'Messages'), 'Conversation')

# 3/7. Extra work approval — src/components/estimates/PublicChangeOrder.tsx (awaiting decision)
PHOTO_A = '''<svg viewBox="0 0 96 96" class="h-24 w-24 rounded" role="img" aria-label="Photo of extra work 1"><rect width="96" height="96" fill="#5b6470"/><rect x="0" y="62" width="96" height="34" fill="#4a525c"/><rect x="30" y="18" width="36" height="52" rx="6" fill="#c9ccd1"/><path d="M30 30 Q48 18 66 30" fill="#d9dce0"/><rect x="30" y="58" width="36" height="12" rx="3" fill="#a9adb3"/><circle cx="40" cy="22" r="3" fill="#b8860b"/><circle cx="56" cy="22" r="3" fill="#b8860b"/><path d="M34 44 h28" stroke="#9aa0a6" stroke-width="2"/></svg>'''
PHOTO_B = '''<svg viewBox="0 0 96 96" class="h-24 w-24 rounded" role="img" aria-label="Photo of extra work 2"><rect width="96" height="96" fill="#7a8794"/><circle cx="48" cy="48" r="34" fill="#2f353b"/><g fill="#6b747d"><path d="M48 48 L48 18 A30 30 0 0 1 72 34 Z"/><path d="M48 48 L74 62 A30 30 0 0 1 52 78 Z"/><path d="M48 48 L24 66 A30 30 0 0 1 22 36 Z"/></g><circle cx="48" cy="48" r="6" fill="#c9ccd1"/><path d="M14 14 L82 82 M82 14 L14 82" stroke="#3a4047" stroke-width="3" opacity=".5"/></svg>'''
PHOTO_C = '''<svg viewBox="0 0 96 96" class="h-24 w-24 rounded" role="img" aria-label="Photo of extra work 1"><rect width="96" height="96" fill="#8a7158"/><g stroke="#6e5843" stroke-width="2">''' + ''.join(f'<path d="M0 {y} H96"/>' for y in range(8, 96, 12)) + '''</g><ellipse cx="44" cy="58" rx="26" ry="16" fill="#3e2f22"/><ellipse cx="40" cy="54" rx="12" ry="7" fill="#2a1f16"/><rect x="58" y="10" width="26" height="30" rx="4" fill="#e8e6e1"/></svg>'''
PHOTO_D = '''<svg viewBox="0 0 96 96" class="h-24 w-24 rounded" role="img" aria-label="Photo of extra work 2"><rect width="96" height="96" fill="#9b8a76"/><rect x="10" y="20" width="76" height="56" fill="#5e4a37"/><path d="M10 48 C30 40 50 60 86 44" stroke="#2e2318" stroke-width="5" fill="none"/><path d="M22 30 l10 14 M60 62 l8 -12" stroke="#2e2318" stroke-width="3"/></svg>'''

def change_order(name, business, photos, scope, price, before, after, approver):
    body = f'''<main class="mx-auto min-h-screen w-full max-w-lg break-words px-4 py-6 theme-page">
<h1 class="theme-text-primary clear-both text-2xl font-bold">{business} needs your OK for extra work</h1>
<section class="theme-card mt-4 space-y-4 p-4" aria-label="Additional work">
<div class="flex flex-wrap gap-2">{photos}</div>
<h2 class="theme-text-primary font-semibold">What</h2><p class="theme-text-label whitespace-pre-wrap">{scope}</p>
<p class="theme-text-primary">Price: {price}</p>
<p class="theme-text-primary">New job total: {before} → <strong>{after}</strong></p>
<p class="theme-text-helper text-sm">Includes tax. Payments and deposits are not subtracted.</p>
<details class="theme-text-helper text-sm"><summary class="min-h-11 cursor-pointer py-2">See original estimate</summary></details>
</section>
<form class="theme-card mt-4 space-y-4 p-4">
<label class="theme-text-label block">Your name<input class="theme-input mt-1 min-h-11 w-full" value="{approver}"></label>
<label class="theme-text-label flex min-h-11 items-start gap-3"><input type="checkbox" class="mt-1 h-5 w-5 shrink-0" checked>I have reviewed the added scope and price.</label>
<p class="theme-text-helper text-sm">By choosing Approve: “I approve this additional scope and price and authorize it to be invoiced.”</p>
<button class="theme-primary-button min-h-11 w-full p-3">Approve</button><button type="button" class="theme-secondary-button min-h-11 w-full p-3">Decline</button>
</form></main>'''
    page(name, body, 'Review additional work')

change_order('extra-work', 'Davis Heating &amp; Air', PHOTO_A + PHOTO_B,
             'Replace the swollen run capacitor on the outdoor unit. The old one is bulging and could fail any day.',
             '$165.00 + $11.55 tax = <strong>$176.55</strong>', '$149.00', '$325.55', 'Linda Park')
change_order('inv-approve', 'Brooks Plumbing', PHOTO_C + PHOTO_D,
             'Subfloor under the upstairs toilet is soft and rotted. Cut out and replace about 3 by 3 feet before setting the new toilet.',
             '$420.00 + $29.40 tax = <strong>$449.40</strong>', '$610.00', '$1059.40', 'Dana Whitfield')

# 4. Invoice, paid — src/app/(dashboard)/invoices/[id]/page.tsx
def line(desc, qty, unit):
    return (f'<div class="px-4 py-3 flex items-start justify-between gap-4"><div class="flex-1 min-w-0">'
            f'<p class="theme-text-primary text-sm font-medium truncate">{desc}</p>'
            f'<p class="theme-text-helper-light text-xs mt-0.5">{qty} × ${unit:.2f}</p></div>'
            f'<p class="theme-text-primary text-sm font-semibold shrink-0">${qty*unit:.2f}</p></div>')

invoice = f'''<div class="px-4 pb-8">
<div class="px-4 pt-4 pb-3"><div class="flex items-center justify-between gap-3"><div class="min-w-0"><h1 class="text-xl font-bold text-white">DHA-1042</h1></div></div></div>
<div class="theme-card mb-4 p-4"><div class="flex items-start justify-between mb-1"><div>
<p class="theme-text-primary font-bold text-lg">DHA-1042</p><p class="theme-text-helper text-sm mt-0.5">Linda Park</p>
<p class="theme-text-helper-light text-xs mt-1">November 3, 2026</p></div>
<span class="inline-block px-3 py-1 rounded-full text-xs font-semibold capitalize bg-green-100 text-green-800">paid</span></div></div>
<div class="mb-4 rounded-[var(--radius)] border border-green-200 bg-green-50 p-4">
<p class="text-green-800 font-semibold">✓ Payment Received</p>
<p class="text-green-700 text-xs mt-1">Paid on November 3, 2026 · Card</p>
<div class="mt-3 flex items-center justify-between border-t border-green-200 pt-3 text-sm"><span class="text-green-800">Balance</span><span class="font-bold text-green-900">$0.00</span></div></div>
<div class="theme-card mb-4 overflow-hidden">
<div class="theme-border border-b px-4 py-3"><p class="theme-text-helper text-xs font-semibold uppercase tracking-wider">Line Items</p></div>
<div class="divide-y divide-[var(--border-default)]">{line('AC tune-up', 1, 149)}{line('Run capacitor, 45/5 MFD', 1, 165)}</div>
<div class="theme-border border-t px-4 py-3 space-y-2">
<div class="flex items-center justify-between text-sm"><span class="theme-text-helper">Subtotal</span><span class="theme-text-primary">$314.00</span></div>
<div class="flex items-center justify-between text-sm"><span class="theme-text-helper">Tax (7.00%)</span><span class="theme-text-primary">$21.98</span></div>
<div class="theme-border flex items-center justify-between border-t pt-2"><span class="theme-text-primary font-bold">Total</span><span class="theme-text-primary text-xl font-bold">$335.98</span></div>
</div></div></div>'''
page('invoice-paid', app_shell(invoice, None, floating=True), 'Invoice')

# 5. Messages list — src/app/(dashboard)/messages/page.tsx + ContactInbox
def row(name, date, preview, unread=0, auto=None):
    p = (f'<p class="mt-1 break-words text-base {"theme-text-primary" if unread else "theme-text-helper"}">{preview}</p>' if not auto
         else f'<p class="mt-1 break-words text-sm text-gray-600 dark:text-gray-300">{auto}</p>')
    badge = f'<span class="rounded-full bg-blue-600 px-2 py-1 text-xs font-bold text-white">{unread}</span>' if unread else ''
    return (f'<li><a class="flex min-h-14 items-center gap-3 px-4 {"py-2" if auto else "py-4"}"><div class="min-w-0 flex-1"><div class="flex items-center justify-between gap-2">'
            f'<span class="break-words {"font-bold" if unread else "font-semibold"}">{name}</span><time class="shrink-0 text-xs theme-text-helper">{date}</time></div>{p}</div>{badge}</a></li>')

inbox = ('<div><div class="px-4 pt-4 pb-3"><div class="flex items-center justify-between gap-3"><div class="min-w-0"><h1 class="text-xl font-bold text-white">Messages</h1></div></div></div>'
         '<ul class="divide-y theme-border" aria-label="Conversations">'
         + row('Marcus Turner', 'Nov 3', 'Perfect, thank you!', unread=1)
         + row('Linda Park', 'Nov 3', 'C (Confirmed)')
         + row('Bill To: Whitfield Rentals', 'Nov 2', 'Approved the extra work on Oak Lane. Thanks for the photos.', unread=2)
         + row('Sarah Mitchell', 'Nov 2', 'You: Running about 15 minutes late. Sorry about that!')
         + row('Daniel Brooks', 'Nov 1', '', auto='Sent automatically · appointment reminder')
         + row('Emily Carter', 'Oct 30', 'You: Thanks again. Invoice is in your texts.')
         + '</ul></div>')
page('messages', app_shell(inbox, 'Messages', unread=3, floating=True), 'Messages')

# 6. What the person at the property sees — a plain phone texting screen.
# Words from src/lib/sms/templates.ts (reminder24hrTemplate) and
# src/app/api/jobs/[id]/on-my-way/route.ts.
def sms(body, when=None):
    t = f'<p style="text-align:center;color:#6b7280;font-size:13px;margin:14px 0 6px">{when}</p>' if when else ''
    return t + f'<div style="max-width:78%;background:#e9e9eb;color:#111;border-radius:18px;padding:10px 14px;font-size:17px;line-height:1.35;margin:4px 0">{body}</div>'
phone = ('<div style="font-family:-apple-system,Helvetica,Arial,sans-serif;background:#fff;min-height:100vh">'
         '<div style="text-align:center;padding:14px 16px 10px;border-bottom:1px solid #e5e7eb">'
         '<div style="width:44px;height:44px;border-radius:50%;background:#9ca3af;color:#fff;margin:0 auto 4px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:18px">BP</div>'
         '<div style="font-size:13px;color:#111">Brooks Plumbing</div></div><div style="padding:6px 14px 20px">'
         + sms("Reminder: Brooks Plumbing is scheduled for Toilet replacement tomorrow in the morning (8am–12pm). Reply C to confirm or R to reschedule. Appointment code: 4f9a2c1b.", 'Mon, Nov 2 · 8:00 AM')
         + '<div style="display:flex;justify-content:flex-end"><div style="background:#2563eb;color:#fff;border-radius:18px;padding:8px 14px;font-size:17px;margin:4px 0">C</div></div>'
         + sms("Mike from Brooks Plumbing is on the way. Estimated arrival: 20 minutes.", 'Tue, Nov 3 · 8:12 AM')
         + '</div></div>')
page('inv-on-my-way', phone, 'Texts')

# 8. Bill To portal home — src/components/gc-portal/GCDashboardClient.tsx + GCPortalTabBar
gc = '''<div class="theme-page min-h-screen"><div class="p-4 pb-24">
<h1 class="text-xl font-bold text-white mb-4">Dashboard</h1>
<div class="grid grid-cols-2 gap-3 mb-6">
<a class="bg-gray-800 rounded-xl p-4 border border-gray-700"><p class="text-gray-400 text-sm">Pending estimates</p><p class="text-2xl font-bold text-white">1</p></a>
<a class="bg-gray-800 rounded-xl p-4 border border-gray-700"><p class="text-gray-400 text-sm">Unpaid invoices</p><p class="text-2xl font-bold text-white">2</p></a>
</div><div class="space-y-4">
<div class="bg-gray-800 rounded-xl p-4 border border-gray-700"><h2 class="font-semibold text-white mb-2">Brooks Plumbing</h2><div class="space-y-1 text-sm">
<a class="block text-blue-400">Estimate #18 — $610.00 (approved)</a><a class="block text-blue-400">Invoice #57 — $1059.40 (sent)</a></div></div>
<div class="bg-gray-800 rounded-xl p-4 border border-gray-700"><h2 class="font-semibold text-white mb-2">Davis Heating &amp; Air</h2><div class="space-y-1 text-sm">
<a class="block text-blue-400">Estimate #31 — $4850.00 (sent)</a><a class="block text-blue-400">Invoice #1038 — $289.00 (sent)</a><a class="block text-blue-400">Invoice #1029 — $612.50 (paid)</a></div></div>
<div class="bg-gray-800 rounded-xl p-4 border border-gray-700"><h2 class="font-semibold text-white mb-2">Carter Electric</h2><div class="space-y-1 text-sm">
<a class="block text-blue-400">Invoice #212 — $375.00 (paid)</a></div></div>
</div></div>''' + tabbar(GC_TABS, 'Dashboard') + '</div>'
page('inv-portal', gc, 'Dashboard')
print('screens written')
