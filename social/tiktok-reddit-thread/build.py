# -*- coding: utf-8 -*-
"""Renders the eight carousel slides as Reddit-style comment cards.

Layout is matched to the reference screenshots: pure black field, a slightly
lifted card band sitting just above centre, avatar + handle + age, body copy,
then the action row. The avatars are flat procedural discs, not Reddit's own
mark, and the only brand artwork used anywhere is the Witness app icon on the
slide that is actually Witness's.
"""
import hashlib, html, json, os

W, H = 1080, 1920
BG        = "#000000"
CARD      = "#0d1013"
META      = "#b7c3c9"
BODY      = "#e3e8ea"
TITLE     = "#f4f6f7"
LINK      = "#8fb3de"
HAIR      = "#2a2d2f"
ACCENT    = "#e82e3b"
FONT = ("-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', "
        "'Noto Sans', Roboto, Helvetica, Arial, sans-serif")
PAL = ["#4d6fa8","#8a5fa3","#c06a45","#3f8f7a","#a8516a","#6f8a45","#3f7287","#9a7430"]
SKIN = ["#f1f3f4","#e8e2d9","#dfe7ee","#f2e9e2"]


def avatar(handle, size=74):
    """A cartoon user avatar: character with hair, clothing and large eyes on a
    coloured disc, in the spirit of a platform avatar builder. Every trait is
    derived from the handle, so each commenter is distinct and stable.

    Deliberately not Reddit's own mascot, which is their trademark: no antenna,
    different head geometry. At 74px the difference reads as "a different
    user's avatar", which is all the slide needs.
    """
    # A supplied image wins: drop av-<handle>.png into this folder and it is
    # used instead of the drawn one, no code change needed.
    supplied = "av-%s.png" % handle.replace("/", "-")
    if os.path.exists(supplied):
        return (f'<img src="{supplied}" alt="" style="width:{size}px;height:{size}px;'
                f'border-radius:50%;display:block;flex:none;object-fit:cover;">')

    h = int(hashlib.sha256(handle.encode()).hexdigest(), 16)
    pick = lambda shift, seq: seq[(h >> shift) % len(seq)]
    bg    = pick(0,  ["#46b3a6", "#f0e9dc", "#2f3d52", "#79aedd", "#ae94d4",
                      "#9cc08b", "#e8a23f", "#d96d63"])
    face  = pick(8,  ["#f6e0cb", "#e4bb96", "#c79470", "#8d6a52", "#a9dcd0"])
    hair  = pick(16, ["#2a2622", "#6b4423", "#cfa02a", "#ab3a2c", "#e6e6e6", "#4a7fb5"])
    cloth = pick(24, ["#2f3a44", "#bc453c", "#3f6fa8", "#e0e0e0", "#4a8a5a", "#6d4a7c"])
    style = (h >> 32) % 4

    hairs = [
        f'<path d="M23 48 q2 -27 27 -27 q25 0 27 27 q-6 -13 -27 -13 q-21 0 -27 13 z" fill="{hair}"/>',
        f'<path d="M23 47 q3 -26 27 -26 q24 0 27 26 q-4 -16 -20 -12 q-12 3 -19 16 z" fill="{hair}"/>'
        f'<path d="M20 44 q-3 14 3 22 q-6 -12 -3 -22 z" fill="{hair}"/>',
        f'<ellipse cx="50" cy="20" rx="11" ry="10" fill="{hair}"/>'
        f'<path d="M24 48 q2 -25 26 -25 q24 0 26 25 q-6 -12 -26 -12 q-20 0 -26 12 z" fill="{hair}"/>',
        f'<path d="M22 46 q4 -25 28 -25 q24 0 28 25 l0 6 q-8 -17 -28 -17 q-20 0 -28 17 z" fill="{hair}"/>',
    ][style]

    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" style="display:block;flex:none;">'
        f'<circle cx="50" cy="50" r="50" fill="{bg}"/>'
        f'<ellipse cx="50" cy="101" rx="33" ry="25" fill="{cloth}"/>'
        f'<rect x="43" y="68" width="14" height="12" rx="6" fill="{face}"/>'
        f'<ellipse cx="50" cy="50" rx="25" ry="26" fill="{face}"/>'
        f'{hairs}'
        f'<ellipse cx="41" cy="52" rx="7" ry="7.8" fill="#ffffff"/>'
        f'<ellipse cx="59" cy="52" rx="7" ry="7.8" fill="#ffffff"/>'
        f'<circle cx="42" cy="53" r="3.4" fill="#23262b"/>'
        f'<circle cx="60" cy="53" r="3.4" fill="#23262b"/>'
        f'<path d="M44 64 q6 4 12 0" stroke="#23262b" stroke-width="2.4" '
        f'fill="none" stroke-linecap="round"/>'
        f'</svg>'
    )


def icon_avatar(size=74, src="witness-icon.png", pad=0):
    inner = (f'<img src="{src}" alt="" style="width:{size-2*pad}px;height:{size-2*pad}px;'
             f'display:block;object-fit:contain;">')
    if not pad:
        return (f'<img src="{src}" alt="" style="width:{size}px;height:{size}px;'
                f'border-radius:50%;display:block;flex:none;object-fit:cover;">')
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:#16161a;'
            f'display:flex;align-items:center;justify-content:center;flex:none;">{inner}</div>')


def shell(inner):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>
 html,body{{margin:0;padding:0;background:{BG};}}
 body{{font-family:{FONT};-webkit-font-smoothing:antialiased;}}
 .frame{{width:{W}px;height:{H}px;background:{BG};position:relative;overflow:hidden;
        display:flex;flex-direction:column;justify-content:center;}}
 .card{{background:{CARD};padding:34px 38px 30px;}}
 .row{{display:flex;align-items:center;gap:18px;}}
 .handle{{font-size:31px;color:{META};font-weight:500;}}
 .body{{font-size:36px;line-height:1.45;color:{BODY};margin-top:22px;
        letter-spacing:-0.005em;text-wrap:pretty;}}
 .foot{{display:flex;align-items:center;justify-content:flex-end;gap:26px;margin-top:26px;}}
 .foot span{{font-size:30px;color:{META};}}
</style></head><body><div class="frame">{inner}</div></body></html>"""


def comment(handle, body, ups, award, av=None, age="4d"):
    inner = (
        f'<div class="card">'
        f'  <div class="row">{av or avatar(handle)}'
        f'    <div class="handle">{handle} &middot; {age}</div>'
        f'  </div>'
        f'  <div class="body">{body}</div>'
        f'  <div class="foot">'
        f'    <span>&middot;&middot;&middot;</span>'
        f'    <span>&#8617; Reply</span>'
        f'    <span>{award}</span>'
        f'    <span style="color:{BODY};">&#8593; {ups}</span>'
        f'    <span>&#8595;</span>'
        f'  </div>'
        f'</div>'
    )
    return shell(inner)


def post(sub, op, title, ups, comments, shares):
    pill = ('display:flex;align-items:center;gap:14px;border:1px solid %s;'
            'border-radius:999px;padding:14px 30px;font-size:30px;color:%s;' % (HAIR, BODY))
    inner = (
        f'<div class="card" style="padding:34px 38px 34px;">'
        f'  <div style="display:flex;align-items:flex-start;gap:18px;">'
        f'    {avatar(sub, 72)}'
        f'    <div style="flex:1;">'
        f'      <div style="font-size:31px;font-weight:700;color:{TITLE};">{sub}</div>'
        f'      <div style="font-size:29px;color:{LINK};margin-top:4px;">{op} '
        f'<span style="color:{META};">&middot; 4d</span></div>'
        f'    </div>'
        f'    <div style="background:#fff;color:#000;border-radius:999px;padding:14px 34px;'
        f'font-size:30px;font-weight:700;flex:none;">Join</div>'
        f'  </div>'
        f'  <div style="font-size:45px;line-height:1.25;font-weight:700;color:{TITLE};'
        f'margin-top:26px;letter-spacing:-0.015em;text-wrap:pretty;">{title}</div>'
        f'  <div style="display:flex;gap:16px;margin-top:30px;flex-wrap:wrap;">'
        f'    <div style="{pill}">&#8593; {ups} <span style="color:{HAIR};">|</span> &#8595;</div>'
        f'    <div style="{pill}">&#128172; {comments}</div>'
        f'    <div style="{pill}">&#8631;</div>'
        f'    <div style="{pill}">&#10150; {shares}</div>'
        f'  </div>'
        f'</div>'
    )
    return shell(inner)


W_BODY = (
 "Recording police without them knowing when you get pulled over. Having lived in both Morocco "
 "and Mexico they have often asked for bribes to let me go."
 "<div style=\'height:26px\'></div>"
 "So I started filming every time I get pulled over and if something happens I report the cop. "
 "Very simple to do using a free app called Witness: Record Beyond Reach which turns your screen "
 "off while you record and uploads the video to your cloud in realtime in case the phone gets "
 "taken.")

SLIDES = [
 ("01-post", post("r/AskReddit", "u/TheOpAccount",
   "What&#8217;s a habit that sounds paranoid until the one day it saves you?",
   "9,412", "4,106", "1,580")),

 ("02-signing", comment("Sequoia_Dusk",
   "Photograph every page of anything you sign, including the blank ones, before you hand it "
   "back. I signed a finance agreement a few years ago and the copy that arrived in the post had "
   "a clause on page four that wasn&#8217;t there in the room. The only reason I won that "
   "argument is that I had timestamped photos of what I actually signed. A blank page at the "
   "bottom of a stack is an invitation.", "18.2k", "&#128548; 34")),

 ("03-plate", comment("mortal_tangerine",
   "Text someone the plate number before you get into any car you didn&#8217;t arrange yourself. "
   "Not a whole speech, just the plate. Takes four seconds and costs you nothing the 999 times "
   "nothing happens.", "16.9k", "&#129303; 27")),

 ("04-screenshot", comment("Halfway_Harold",
   "Screenshot the listing. Screenshot the conversation. Screenshot the refund policy the day you "
   "buy it. People edit things quietly and then act like it always said that.", "15.5k",
   "&#129327; 41")),

 ("05-witness-a", comment("witness.app",
   "The moment someone asks you for cash to make a ticket go away, the recording is the entire "
   "ballgame. The problem is that reaching for your phone is the exact moment it stops being "
   "yours. Witness records with the screen fully black and backs the footage up to a cloud "
   "account you own every 15 seconds, so it is off the phone before the phone can be. Free.",
   "14.1k", "&#128274; 28", av=icon_avatar(src="witness-mark.png", pad=13))),

 ("05-witness-b", comment("getwitness", W_BODY, "14.1k", "&#128274; 28",
   av=icon_avatar(src="witness-icon.png"))),

 ("05-witness-c", comment("witness_ios", W_BODY, "14.1k", "&#128274; 28",
   av=icon_avatar(src="witness-mark.png", pad=13))),

 # Default-style avatar, same procedural disc as the other seven commenters.
 # The handle is what discloses the account in a Reddit comment, so the avatar
 # is free to be the generic one.
 ("05-witness-d", comment("witness.app", W_BODY, "14.1k", "&#128274; 28")),

 ("05-witness-e", comment("getwitness", W_BODY, "14.1k", "&#128274; 28")),

 ("06-guided", comment("nocturnal_dentist",
   "Turn on Guided Access before you hand your phone to anyone. Stranger taking your photo, "
   "repair counter, doesn&#8217;t matter. It locks them into one app and nothing else. Thirty "
   "seconds to set up and I&#8217;ve used it way more than I expected to.", "12.8k",
   "&#129504; 19")),

 ("07-walkthrough", comment("Bramblewick_",
   "Record the walkthrough when you move in. Every wall, every appliance, say the date out loud. "
   "Landlords have superb memories right up until the deposit is due back.", "11.7k",
   "&#128128; 33")),

 ("08-meds", comment("quiet_kiln",
   "Keep a photo of your insurance card and every prescription label in one album. The day you "
   "actually need them you will be in no condition to go digging for the paper version.",
   "9.4k", "&#128557; 22")),
]

names = []
for name, doc in SLIDES:
    open(f"slide-{name}.html", "w", encoding="utf-8").write(doc)
    names.append(f"slide-{name}")
    print("wrote", f"slide-{name}.html")
json.dump(names, open("order.json", "w"))
