"""
Everything the bot says about WoW: Forever lives here. Edit freely.

Compiled Oct 24, 2026 from Blizzard posts and coverage (Warcraft Tavern, Icy Veins,
Wowhead, Kami Labs, timesaver.gg, Raider.IO bracket data).

Forever is NOT retail and NOT Classic:
  - no realms: one mega-realm per ruleset (Normal / PvP / RP / RP-PvP; Hardcore later) per region
  - PvP ruleset locks you to one faction per account
  - no cross-ruleset grouping, no character transfers at launch
  - PvP = Honor (currency) + Rank Points (14-rank personal track, weekly cap), no rating
"""
from datetime import datetime, timezone


# ------------------------------------------------------------------ 1.11: datamined content
class DM(str):
    """A tip or fact that comes from game files or the beta client, not a Blizzard announcement.
    Shown with a ⛏️ datamined label; servers can hide all of it with /datamined (on by default)."""
    source = ""


def dm(text: str, source: str = "") -> DM:
    s = DM(text)
    s.source = source
    return s


DM_LABEL = " *(⛏️ datamined, may change)*"


def is_dm(item) -> bool:
    return isinstance(item, DM) or (isinstance(item, tuple) and any(isinstance(x, DM) for x in item))


def show(item):
    """The text as players see it: datamined items get their label."""
    return f"{item}{DM_LABEL}" if isinstance(item, DM) else item

# ------------------------------------------------------------------ milestones
# Nov 4, 2026 3:00 PM PST == 23:00 UTC (DST ends Nov 1, so PST not PDT)
LAUNCH = datetime(2026, 11, 4, 23, 0, tzinfo=timezone.utc)
# Raids unlock Dec 9 at 3:00 PM PST globally (23:00 UTC), per Blizzard (news.blizzard.com/en-us/article/24320506).
# Still treated as a date-only milestone (count days, no exact time).
RAIDS_DATE = "2026-12-09"

DEFAULT_TZ = "America/Chicago"
DEFAULT_POST_TIME = "12:00"
BRAND_COLOR = 0x3FA7D6
NEWS_COLOR = 0xD85A30
GREEN = 0x1D9E75

# (iso date, text). Shown in /dates and used for "Next up".
KEY_DATES = [
    ("2026-10-27", "Name reservation opens, 1 PM Pacific / 3 PM Central (Skyborne pack owners; 3 names)"),
    ("2026-11-03", "Name reservation ends"),
    ("2026-11-04", "Launch"),
    ("2026-12-09", "Raids unlock, 3 PM Pacific / 5 PM Central: Barrow Deeps (10), Hyjal Summit (20) and Onyxia's Lair (40)"),
    ("2027-02-04", "Hardcore ruleset launches, 3 PM Pacific / 5 PM Central"),
]
PAST_DATES = [
    ("2026-09-12", "Announced at BlizzCon"),
    ("2026-09-17", "Beta opens"),
    ("2026-10-17", "Forever Open qualifiers"),
    ("2026-10-18", "Forever Open finals"),
    ("2026-10-21", "Open stress test"),
    ("2026-10-23", "Beta closes"),
]
LATER = [("Spring / Summer 2027", "Major content updates")]
# 1.12: "Next up" line on daily posts after raids. (show until, text). Update when Blizzard dates these;
# an entry stops showing after its date so posts never point at something stale.
NEXT_UP = [
    ("2027-02-04", "Hardcore ruleset, Feb 4 at 3 PM Pacific / 5 PM Central"),
    ("2027-09-22", "Major content updates, spring and summer 2027"),
]

# One-off pings to every server at an exact time (UTC). (iso datetime, key, text)
EVENT_PINGS = [  # (UTC time, key, text). Times checked against Blizzard's announcement on Oct 27.
    ("2026-10-27T19:30:00+00:00", "names-30m",
     "📛 **Name reservation opens in 30 minutes** (<t:1793131200:t> your time · 1 PM Pacific / 3 PM Central).\n"
     "Who: Skyborne Heroic or Epic pack owners, or the Warcraft Forever Collection, on the account that bought it.\n"
     "You get **3 names total across all rulesets**. Names are first + last, and only the full pair has to be unique, "
     "so have a few combos ready. Open Battle.net now so you're not stuck patching at 3."),
    ("2026-10-27T20:00:00+00:00", "names-open",
     "📛 **Name reservation is open now.** First come, first served, so go get your name.\n"
     "-# PvP ruleset → Horde. Creating the character now also protects you if Blizzard pauses new characters "
     "for a crowded faction on launch night. Runs through Nov 3."),
    ("2026-11-03T16:00:00+00:00", "names-last",
     "⏰ **Last day of name reservation.** If you haven't locked in your name yet, today's the day."),
]

# Shown at the top of the daily post on that date.
TODAY_CALLOUTS = {
    "2026-10-26": "📛 **Name reservation opens tomorrow at 1 PM Pacific / 3 PM Central.** 3 names total across all rulesets. Pick your first + last name ideas tonight (`/faq` has the rules).",
    "2026-10-27": "📛 **Name reservation opens today at 1 PM Pacific / 3 PM Central.** Skyborne pack owners can reserve **3 names total** across all rulesets, through Nov 3. Create your characters now rather than on launch night: if a faction gets crowded on PvP, Blizzard can pause *new* characters.",
    "2026-11-03": "⏰ **Last day of name reservation.**",
    "2026-11-04": "🚀 **It's launch day.**",
    "2026-12-09": "🐉 **Raid day.** Barrow Deeps, Hyjal Summit and Onyxia's Lair all open today at 3 PM PST · 5 PM CST · 6 PM EST · 23:00 UTC.",  # noon post is before unlock: don't say "open" yet
    "2026-12-10": "🧭 **The countdowns are done, but Forever Sherpa isn't.** Daily posts keep going: tips, news, clips and the roll call, for as long as you're playing.",
}

# ------------------------------------------------------------------ matching
# Text matching for news/clips. Normalized (lowercase, no punctuation/accents).
FOREVER_ALIASES = [
    "wow forever", "world of warcraft forever", "warcraft forever", "wowforever",
    "forever beta", "forever open", "forever launch", "forever stress test",
    "classic plus", "classic+", "skyborne", "darkspear islands", "zephras",
    "barrow deeps", "shen dralas", "shendralas", "riverglades",
]
# "forever" alone counts only if one of these also appears
FOREVER_WEAK = ["forever"]
WOW_CONTEXT = ["wow", "warcraft", "azeroth", "horde", "alliance", "blizzard", "raid", "dungeon", "classic"]

# Until Twitch adds a Forever category, also show WoW-category clips from STREAMERS (labeled as WoW).
CLIPS_LOOSE_UNTIL_CATEGORY = True
CLIPS_LOOSE_MAX = 2
CLIP_MIN_VIEWS = 20  # 1.6.1: skip clips almost nobody watched

# Twitch category names to try, in order. First hit wins; WoW main category is the fallback.
TWITCH_GAME_NAMES = [
    "World of Warcraft: Forever", "World of Warcraft Forever", "WoW: Forever", "WoW Forever",
]
TWITCH_FALLBACK_GAME = "World of Warcraft"

# Pinned streamers (Twitch logins). Their clips get a boost; the category feed finds everyone else.
# "tipsout" removed: login not found on Twitch (Oct 25). Check the event=twitch_login_not_found log line.
STREAMERS = ["summit1g", "xaryu", "esfandtv", "sodapoppin", "zackrawrr", "pikabooirl"]

# Optional YouTube channels: {display name: channel_id starting "UC"}. Leave empty to skip.
YOUTUBE_CHANNELS: dict[str, str] = {}

# YouTube videos in posts. Turned off in 1.1.1 (picks weren't great). Set True to bring them back;
# the fetch code and YOUTUBE_API_KEY handling are kept.
SHOW_YOUTUBE = False

# Notifications. Off since 1.1.2: no @role pings, and no standalone reminder / launch-countdown posts
# (daily posts already carry that info). Set True to bring back pings, the name-reservation alerts,
# launch-night countdown posts, and the 🔔 opt-in button on the pinned card.
NOTIFY = False

# 1.3.3: the name-reservation alerts (EVENT_PINGS below) post again as plain channel messages.
# No @role pings unless NOTIFY is also True. Launch-night countdown posts stay off.
EVENT_POSTS = True

# 1.12: launch-night posts in each countdown channel, minutes before launch (0 = servers live).
# Plain posts, no pings (pings only if NOTIFY is True, which then sends all three milestones).
LAUNCH_POST_MINUTES = (60, 0)

# 1.12: one follow-up for servers that added the bot but never set it up. Sent once, in the welcome
# channel, between these many hours after joining (older servers are left alone).
SETUP_REMINDER_AFTER_H = 4
SETUP_REMINDER_UNTIL_H = 24 * 7

# 1.6: WoW: Forever service status from Blizzard Support's Bluesky (free public API, no key).
# Starts watch-only: logs event=status_would_post. Flip STATUS_POST_TO_CHANNELS once the logs look right.
STATUS_SOURCES = [{"name": "Blizzard Support", "handle": "support.blizzard.com"}]
STATUS_POST_TO_CHANNELS = False
STATUS_CHECK_MINUTES = 5
STATUS_MAX_AGE_H = 6

# Policy pages live in the ForeverSherpa/foreversherpa.github.io repo (GitHub Pages).
SITE_URL = "https://foreversherpa.github.io"
TERMS_URL = SITE_URL + "/terms.html"
PRIVACY_URL = SITE_URL + "/privacy.html"
BOT_INVITE_URL = ("https://discord.com/oauth2/authorize?client_id=1563945999670706297"
                  "&scope=bot+applications.commands&permissions=19456")

# News sources. Each tries feed URLs in order, then RSS autodiscovery on the homepage.
# Removed after first live run (Oct 25): Blizzard (no public RSS; Wowhead mirrors blue posts),
# Icy Veins (403s bots; not worth working around).
NEWS_SOURCES = [
    {"name": "Wowhead", "feeds": ["https://www.wowhead.com/news/rss/all", "https://www.wowhead.com/news/rss/classic"],
     "home": "https://www.wowhead.com/news", "trusted": False},
    {"name": "Warcraft Tavern", "feeds": ["https://www.warcrafttavern.com/feed/", "https://www.warcrafttavern.com/forever/feed/"],
     "home": "https://www.warcrafttavern.com/forever/news/", "trusted": False},
    {"name": "MassivelyOP", "feeds": ["https://massivelyop.com/feed/"],
     "home": "https://massivelyop.com/", "trusted": False},
]
# trusted=True: everything from that source counts as Forever news only if it matches aliases too.
# (Kept as a flag in case Blizzard gets a Forever-only feed later.)

# Clip titles containing these get skipped (new players in the channel).
TITLE_BLOCKLIST = ["fuck", "shit", "bitch", "cunt", "nigg", "fag", "retard", "rape", "kys", "porn", "nsfw"]

CLASSES = ["Warrior", "Paladin", "Hunter", "Rogue", "Priest", "Shaman", "Mage", "Warlock", "Druid"]

# ------------------------------------------------------------------ daily rundowns
# Key = calendar days until launch (in the server's time zone) on the day of the post.
# "new" = plain English for first-timers. "vets" = the detail. "special" plugs in a block.
RUNDOWNS = {
    11: {"title": "What is WoW: Forever?",
         "new": "A fresh version of World of Warcraft that starts from the 2004-era world and adds new zones, dungeons and story. Your normal WoW sub covers it. Everyone starts at level 1 on Nov 4.",
         "vets": "Blizzard's official Classic+. Set after the fall of Lordaeron, before Molten Core. Level cap is 60 permanently; progress comes from new content at 60, not new levels. Lives alongside retail and Classic."},
    10: {"title": "The $100K beta duel tournament", "special": "tourney",
         "new": "Streamers ran a 1v1 dueling tournament on the beta, Horde side, PvP rules, level 30. 1,380 players checked in. A Warlock won $50,000.",
         "vets": "Warlockguy (20th seed, last lock in via tiebreakers) dropped G1, then beat Neepzen 3–1. Shamans took 3rd and 4th. #1 seed Korleone went out 9th–12th."},
    9: {"title": "Rulesets: there are no realms",
         "new": "You don't pick a server. You pick a ruleset: Normal, PvP, Roleplay or Roleplay-PvP. Everyone on the same ruleset in your region plays in one big shared world. We're on **PvP, Horde**.",
         "vets": "One mega-realm per ruleset per region, with layering. PvP ruleset = one faction per account. No cross-ruleset grouping, no transfers at launch. Hardcore opens Feb 4, 2027; dead Hardcore characters can move to another ruleset, PvP included."},
    8: {"title": "Names work differently", "callout_date": "2026-10-27",
         "new": "Every character gets a first and a last name. Someone else can have your first name, but not your full name.",
         "vets": "Uniqueness is regional since realms are gone. Reservation (Oct 27–Nov 3) needs the Heroic pack or higher and is tied to the account that bought it. Blizzard may temporarily limit character creation on the PvP ruleset for an overloaded faction, so reserve early."},
    7: {"title": "Four new regions",
         "new": "Forever adds four zones that never existed in the original game, from a new starter island to an endgame mountain.",
         "vets": "**Mount Hyjal** (endgame, Hyjal Summit plus a Barrow Deeps entrance) · **Shen'dralas** (the ruins between Mulgore and Desolace) · **Riverglades** (EK east coast, ~35–45, 150+ quests) · **Zephras Isle** (Skyborne start, 1–12)."},
    6: {"title": "Nine new dungeons",
         "new": "Dungeons are 5-player group zones with bosses and loot. Forever launches with nine brand-new ones from level 13 to 60.",
         "vets": "Hall of Thanes 13–18 · Ruins of Lordaeron 15–20 · Whelgar's Excavation 24–29 · City of Dalaran 28–33 · Drowned City 35–40 · Krol'dok Stronghold 40–55 (outdoor) · Alcaz Prison 48–53 · Blackmaw Hold 55–60 · Shaper's Terrace 58–60."},
    5: {"title": "The Skyborne",
         "new": "A new playable race: wind-touched elves who start on their own island. On Horde, they can be Shamans.",
         "vets": "Highborne exiles tied to Skywall. Faction picked at creation: Horde via the Earthen Ring (Shaman), Alliance via the Kirin Tor (Mage). Also Warrior, Hunter, Rogue, Druid, with their own druid forms. Needs the Skyborne Heroic Pack or higher."},
    4: {"title": "PvP: honor, ranks, Darkspear Islands",
         "new": "Battlegrounds are team PvP matches you queue for. Win, earn Honor, buy PvP gear. Ranks unlock rewards like a trinket, cloaks, mounts and epic weapons.",
         "vets": "Honor is a currency (blue and epic PvP sets), normalized across BGs. Rank Points fill a 14-rank personal track with a weekly cap, not the old ladder. Seasonal weekly tasks give bonus points and Legacy Points. New 15v15 Darkspear Islands: EotS-style flag plus AB-style caps. No arena or rating."},
    3: {"title": "New systems",
         "new": "Small quality-of-life changes: camp out with friends for a bonus, earn perks for your alts, and choose old-school or updated character models.",
         "vets": "**Camping** (craft at others' camps, shared rest buff) · **Legacy** (each 1–60 finish unlocks alt perks; shared across rulesets except Hardcore) · opt-in **transmog** · HD/classic model toggle · controller support · no flying, no level scaling."},
    2: {"title": "Raids and the roadmap",
         "new": "Raids are big group boss fights. The first three open Dec 9, about five weeks after launch.",
         "vets": "Barrow Deeps (10), Hyjal Summit (20) and Onyxia's Lair (40) on Dec 9. ||Barrow Deeps reportedly once held a certain infamous demon hunter.|| Hardcore on Feb 4, 2027, major updates spring and summer 2027, including a 'revamped iconic raid'."},
    1: {"title": "Launch-day checklist",
         "new": "Tomorrow. Make sure your sub or game time is active, pre-install from the Battle.net dropdown, and pick **PvP ruleset → Horde**.",
         "vets": "Beta and stress-test characters are wiped. Expect queues and layering at launch. PvP faction lock is per account, so don't test an Alliance alt on PvP first."},
    0: {"title": "Launch day",
         "new": "Servers open at the time below. See you in Azeroth.",
         "vets": "Expect queues. Group with friends early so you land on the same layer."},
}

NEWBIE_TIPS = [  # 1.2.2: "**do this** → benefit", no tips a Horde PvP player already knows
    "**Set your hearthstone at the inn closest to where you'll quest next, not where you are** → your hearth back ends your night next to tomorrow's quests.",
    "**Visit your class trainer on every even level** → new ranks and spells come every couple of levels, and missing them is the most common reason a new character feels weak.",
    "**Pick up two gathering professions from level 1 (Herbalism and Mining is a classic pair)** → you sell what you pick up along the way, and that's what pays for your mount at 40.",
    "**Start setting gold aside early for level 40** → riding plus your first mount costs about 100 gold, and that's the biggest purchase you'll make while leveling.",
    "**Skip mobs with a gold dragon on their portrait unless you're grouped** → they're elites built for groups, and they're the most common early death.",
    "**Spend your first talent points at 10, then check a guide before you hit 20** → Forever reworked the talent trees, so a build from the original game won't carry over.",
    "**Ask a city guard for directions** → they put a mark on your map for the bank, trainers, flight master and more.",
    "**Move your abilities onto keys around WASD early** → you'll be able to move and fight at the same time. `/keybinds` shows a starting layout for your class.",
    "**Queue a battleground even when your team looks outmatched** → you earn Honor win or lose, and a win only adds more on top.",
    "**Don't judge gear by how it looks** → transmog is opt-in, so a player in starter-looking clothes might be wearing their best gear under it.",
    "**Run your first dungeons with a guildmate who knows the route** → you'll learn the pulls and the loot rules without losing a group to a wipe.",
]

# tag: "new" | "vet" | "horde" (horde = only shown when server faction is horde)
DID_YOU_KNOW = [
    ("new", "Your regular WoW subscription already includes Forever. No separate purchase."),
    ("new", "Forever is set before Molten Core opened, which is why the original raids are still locked."),
    ("new", "There are no flying mounts and no level scaling. Zones stay as dangerous as they were built."),
    ("new", "Original 2004 WoW launched with zero battlegrounds. Forever launches with a brand-new 15v15 one."),
    ("new", "Controllers are officially supported in Forever."),
    ("vet", "Launch ships with nine new dungeons and over 1,000 new quests across 1–60."),
    ("vet", "Darkspear Islands mixes Eye of the Storm's neutral flag with Arathi Basin–style capture points."),
    ("horde", "In Darkspear Islands, the Horde fights alongside the Darkspear trolls; the Alliance shows up as the Theramore Expeditionary Force."),
    ("vet", "Skyborne keep vanilla's asymmetry: Shaman only on Horde, Mage only on Alliance."),
    ("vet", "Talent trees drop a lot of the boring +1% talents in favor of choices you actually feel."),
    ("vet", "Paladins get a new seal built for tanking, plus some group-healing talents."),
    ("vet", "Dwarves deal +5% damage to beasts, and Undead get a chance to drain health. Racials got a pass."),
    ("vet", "Tidal Charm and Whitemane's Chapeau come back reworked among hundreds of items with new effects."),
    ("vet", "Riverglades is a 35–45 zone about everyday frontier life rather than world-ending stakes."),
    ("vet", "Honor gains are normalized across battlegrounds, so there's no reason to farm only Alterac Valley."),
    ("vet", "Rank Points have a weekly cap. No more account-sharing to keep a rank."),
    ("vet", "Legacy Points are shared account-wide across rulesets, except Hardcore."),
    ("vet", "Blizzard dev Aggrend said the beta found more problems in six hours than six months of internal testing."),
    ("vet", "The beta queue on day one passed 17,000 players."),
    ("horde", "17 of the 36 Forever Open finalists were Undead. Will of the Forsaken vs. Fear was huge."),
    ("vet", "Soul Link moved from a 31-point to a 21-point talent, so it's live at level 30. Every Warlock finalist ran 21 in Demonology."),
    ("vet", "All four Mage finalists in the Forever Open lost in the same round and split the Mage prize, about $1,389 each."),
    ("vet", "Blizzard built a dueling arena in Hyjal Crater for Forever Open finals day, even though it was a community event."),
    ("vet", "The Forever Open grand final ended around 4:30 AM Paris time, hours past schedule."),
    ("vet", "The collector's edition statue, a dwarf and a bear, is a nod to Hardcore and to November 2004."),
    ("vet", "The roadmap has a mystery 'revamped iconic raid' in summer 2027."),
]

# ------------------------------------------------------------------ layer 3: pro tips
# One concrete, actionable tactic per day, tied to that day's topic. Sources: Blizzard posts,
# Warcraft Tavern XP/riding/profession guides, Method camping + mount guides (Oct 2026).
PRO_TIPS = {
    11: "Set your hearthstone at a big quest hub like the Crossroads, not your starter inn, and click every flight master you pass. Long flights only work if you've unlocked the stops in between.",
    10: "Undead vs a Warlock: save Will of the Forsaken for the Fear, not the first stun you see. It breaks Fear, Charm and Sleep, which is exactly what locks lean on.",
    9: "Agree on PvP + Horde with your friends **before** anyone makes a character. One Alliance test character on the PvP ruleset locks your whole account out of Horde there.",
    8: "Pick two or three first + last name combos before Oct 27. The full name has to be unique across the region, so popular first names need a good surname.",
    7: "When the Barrens dries up in your mid-30s, head to Riverglades: 150+ new quests built for roughly 35–45.",
    6: "Run dungeons with people near your level. Kill XP in dungeons went up 50% on Nov 8, but a higher-level member still cuts everyone's kill XP. Quest turn-in XP is never reduced by grouping.",
    5: "Horde Skyborne buy riding and Galestrider mounts from Genn Fairweather on Zephras Isle. Other races' mount vendors won't sell to you until Exalted.",
    4: "Darkspear Islands: take bases first, then run the center flag to a base you own. A flag with no friendly base to score at is wasted. First team to 2,000 points wins.",
    3: "Logging out in the field? Put down a Cozy Sleeping Bag. Lying on it counts as a rested area, so you keep earning rested XP while offline.",
    2: "Camp buffs don't stack with class buffs (camp Kings is 8% vs the real 10%). In raids, treat camps as a backup for missing classes, not a bonus.",
    1: "Don't power-level with a much higher friend for kills: it tanks your XP. Quest together instead; turn-in XP isn't affected by grouping.",
    0: "Starting zones will be packed. Only the first player or group to tag a mob gets credit, so group up with people hunting the same mob instead of racing them.",
}

# ------------------------------------------------------------------ layer 4: deep dives
# Behind the 🔎 button on each post (private reply, so the channel stays clean).
# Keyed by days-to-launch, or by topic name for post-launch rotation.
DEEP_DIVES = {
    11: ("Getting around Azeroth", [
        "**No mount until 40.** Budget about 100g for Apprentice Riding plus your first mount. Skip trainer ranks you won't use to save up.",
        "**Travel order:** hearthstone > Mage portal / Warlock summon > flight path > zeppelin. No modern-style portal rooms.",
        "**Other continents:** zeppelins and boats only, unless a Mage or Warlock helps.",
        "**Lost?** Ask any guard: it marks the bank, trainers and more on your map.",
        "**Shamans and Druids** are the only classes with a travel form before 40.",
    ]),
    10: ("Reading the tournament data", [
        "**Who:** 36 finalists, top 4 of each class after six Swiss rounds with 1,380 players.",
        "**Warlocks:** 26–7 in duels vs other classes. Soul Link at 21 points plus pet scaling made them hard to kill at 30. Launch tuning cut pet health to 2 per point of Stamina (was 7.5).",
        "**Shamans** were the other standout: 19–11 and both 3rd and 4th place.",
        "**Mages** went 4–12 on finals day, after a week of forum calls to nerf them. Hype isn't results.",
        "**Why it may not hold at 60:** more trinkets and Fear answers, damage outscaling healing, and BGs where nobody is forced to stand and duel.",
        "**Pick your class for fun first.** No arena is announced; Forever PvP is battlegrounds and world PvP.",
    ]),
    9: ("Rulesets in practice", [
        "**Normal / PvP / Roleplay / Roleplay-PvP** at launch; **Hardcore** on Feb 4, 2027. Each is one big world per region, split into layers when busy.",
        "**PvP = one faction per account.** Normal and RP don't lock you.",
        "**No cross-ruleset grouping** and **no transfers at launch**: your ruleset is where your friends must be.",
        "**Shared across rulesets:** collections and Legacy points (not Hardcore).",
        "**Hardcore deaths** can move to another ruleset, PvP included.",
        "**Faction balance:** Blizzard pauses new characters for an overloaded faction on PvP. Horde hit the lock on launch night, and it switches on and off as the split evens out.",
    ]),
    8: ("Name reservation checklist", [
        "**Window:** Oct 27 → Nov 3. Needs the Skyborne Heroic Pack or higher.",
        "**Tied to the account** that bought the pack.",
        "**Two-part names:** first names can repeat; full names can't.",
        "**Make your PvP Horde character first.** That locks the right faction for your account on PvP.",
        "**Not guaranteed:** if a combo is taken, try a different surname rather than a misspelled first name.",
    ]),
    7: ("Zone guide", [
        "**Zephras Isle (1–12):** Skyborne start. Highborne exiles allied with wind spirits.",
        "**Riverglades (~35–45):** EK east coast between Redridge, Burning Steppes, Badlands and Swamp of Sorrows. 150+ quests, home of Krol'dok Stronghold.",
        "**Shen'dralas:** the ruins between Mulgore and Desolace, with Shen'dralar, Gordunni and Magram, tied to Maraudon and Razorfen Downs.",
        "**Mount Hyjal (endgame):** Darkwhisper Gorge, Hyjal Summit, and one of three Barrow Deeps entrances.",
    ]),
    6: ("Dungeon tips", [
        "**Group:** tank, healer, three damage. Talk before you pull.",
        "**Level spread matters:** high-level members lower everyone's kill XP.",
        "**Cross-faction sneaking:** Horde must sneak into Hall of Thanes (Ironforge); Alliance sneaks into Ruins of Lordaeron.",
        "**Krol'dok Stronghold (40–55)** is outdoors, and cultists chant there at night.",
        "**Alcaz Prison (48–53)** is enterable for the first time ever.",
        "**Endgame pair:** Blackmaw Hold (55–60, Azshara) and Shaper's Terrace (58–60, Un'Goro).",
    ]),
    5: ("Skyborne for Horde", [
        "**Horde Skyborne** work with the Earthen Ring and unlock **Shaman**.",
        "**Also:** Warrior, Hunter, Rogue and Druid, with unique druid forms.",
        "**Start:** Zephras Isle, levels 1–12.",
        "**Mounts:** Galestriders from Genn Fairweather at Fairweather Stables.",
        "**Needs** the Skyborne Heroic Pack or higher.",
    ]),
    4: ("PvP deep dive", [
        "**Darkspear Islands:** 15v15, levels 30–60, off Dustwallow Marsh. Four capture points plus a center flag; first to 2,000.",
        "**Queue** from a battlemaster in a capital, in the Barrens, or the Darkspear Raiders base at Merchant Coast.",
        "**Darkspear rep** unlocks vendor trinkets, rings, cloaks, weapons and armor; Exalted unlocks a tabard questline. Turn in Marks of Honor.",
        "**Honor** buys a blue PvP set and an epic PvP set. Gains are normalized across BGs.",
        "**Rank Points** climb a 14-rank track with a weekly cap. Ranks reset each season.",
        "**Rank rewards:** 2 trinket · 3 cloaks · 4 necklace · 5 combat potions · 7 battle standard · 9 epic boots token · 11 mounts · 14 epic weapons.",
    ]),
    3: ("Camping and leveling speed", [
        "**Start:** Cooking gives you a Basic Campfire at skill 1; \"The Great Outdoors\" around level 5 walks you through it.",
        "**Campfire tiers:** Cooking 1 (3 items), 90 (5), 200 (10). Each player adds one item.",
        "**Best leveling items:** Leatherworking Camp Tent (rested XP worth 5% of a level for everyone sitting nearby) and Cozy Sleeping Bag (up to +3% XP, counts as rested).",
        "**Rested XP** doubles kill XP; it builds 5% of a level per 8h, up to 150%.",
        "**Well Fed** cooking food: +5% kill XP for about 15 minutes.",
        "**Other camp buffs:** Mining melee AP, Skinning crit, Herbalism intellect, Engineering repair vendor, Fishing 8% stats.",
    ]),
    2: ("Gearing toward Dec 9", [
        "**Raids:** Barrow Deeps (10), Hyjal Summit (20) and Onyxia's Lair (40).",
        "**Stock up on consumables:** an Alchemist + Herbalist in the guild keeps everyone in potions.",
        "**Save gold:** Journeyman Riding is 1,000g at 60, epic mounts 200g each.",
        "**Discounts:** Honored with your home faction is 10% off riding and mounts; the Bartering Legacy talent adds up to 10% off mounts.",
        "**Warlocks** get a free level-40 mount quest (Summon Felsteed).",
    ]),
    1: ("Launch-night game plan", [
        "**Before:** sub or game time active, client pre-installed, addons updated.",
        "**Create:** PvP ruleset → Horde → your reserved name.",
        "**Group early** so you land on the same layer.",
        "**Learn Cooking** early for campfires; pick a gathering profession for gold.",
        "**Expect** queues, crowded starting zones and mob tagging. Group up rather than compete.",
    ]),
    0: ("First hour checklist", [
        "**Grab every flight path** and set your hearthstone at a hub.",
        "**Learn Cooking** for a Basic Campfire; \"The Great Outdoors\" around level 5 shows you how camping works.",
        "**Two gathering professions** (like Herbalism and Mining) fund your level-40 mount.",
        "**Train spells** every couple of levels.",
        "**On PvP,** watch for Alliance in contested zones and travel with friends.",
    ]),
    # ---- post-launch rotation topics
    "leveling": ("Leveling faster", [
        "**Rested XP** doubles kill XP. Log out in inns, cities or on a Cozy Sleeping Bag.",
        "**Gray quests and mobs** (5+ levels below) give no XP; quests over 5 levels below lose 10–20% per level.",
        "**Grouping:** big parties split kill XP; quest turn-ins are never reduced.",
        "**Dungeons:** kill XP inside dungeons went up 50% on Nov 8, so repeat runs pay better than they did at launch.",
        "**Well Fed** food adds +5% kill XP; the Camp Tent adds rested XP worth 5% of a level.",
        "**Explore:** new areas give a little XP.",
    ]),
    "gold": ("Gold basics", [
        "**Target:** about 100g by 40 for your first mount, 1,000g by 60 for Journeyman Riding.",
        "**Gathering pays:** Herbalism, Mining and Skinning sell steadily early on.",
        "**Alchemy + Herbalism** is the classic gold-making pair.",
        "**Discounts:** Honored with your home faction saves 10% on riding and mounts.",
    ]),
    "professions": ("Professions in Forever", [
        "**Two primaries** plus all three secondaries (Cooking, First Aid, Fishing). Secondaries can't be unlearned.",
        "**Caps:** Apprentice 75 · Journeyman 150 (lvl 10) · Expert 225 (lvl 20) · Artisan 300 (lvl 35).",
        "**No passive bonuses.** Value comes from crafts and camp items, which unlock at skill 20, 140 and 300.",
        "**New UI:** a profession window (K), recipe search and tracking, and a separate reagent bag slot.",
        "**Pairs:** Alch + Herb, BS + Mining, Eng + Mining (PvP), Ench + Tailoring, LW + Skinning.",
        "**Tauren Cultivation** lets you pick herbs without Herbalism, or doubles yield with it.",
    ]),
    "pvp": ("PvP progression", [
        "**Honor** buys blue and epic PvP sets; it's normalized across BGs, and holiday-week BGs give extra.",
        "**Rank Points** have a weekly cap, so steady play beats marathons. Ranks reset each season.",
        "**Weekly tasks** give bonus Honor, Rank Points, and sometimes a Legacy Point.",
        "**Darkspear Islands:** bases first, then flag to a base you own. First to 2,000.",
    ]),
    "travel": ("Travel and mounts", [
        "**Mount at 40:** 100g for Apprentice Riding with your first mount; extra colors 20g.",
        "**Epic at 60:** 1,000g Journeyman Riding, 200g per epic mount, +100% speed.",
        "**Horde vendors:** wolves in Orgrimmar, raptors in Sen'jin, kodos in Bloodhoof, skeletal horses in Brill.",
        "**Free mounts:** Warlocks via the level-40 Summon Felsteed quest; Horde Paladins have their own quest.",
    ]),
}
POST_LAUNCH_TOPICS = ["leveling", "professions", "travel", "gold", "pvp"]

# Short tips for /tips <topic>, and the rotating daily "New player tip" (basics).
TIPS = {"basics": NEWBIE_TIPS}  # topics are filled in below (1.8.1 tips pass)

# ------------------------------------------------------------------ tournament
TOURNEY = {
    "summary": (
        "Community event by **Tips Out**, streamed by **Esfand** and **Xaryu**; **TimTheTatman** doubled "
        "the pot to $100K. Level-30 Horde characters on the beta PvP ruleset. Oct 17: six Swiss rounds, "
        "1,380 checked in. Oct 18: top 4 per class (36) in double elimination."
    ),
    "top8": [
        ("1", "Warlockguy", "Warlock"), ("2", "Neepzen", "Warlock"), ("3", "Cdewx", "Shaman"),
        ("4", "Oddwaffletv", "Shaman"), ("5–6", "Minpojke", "Druid"), ("5–6", "Azzu", "Paladin"),
        ("7–8", "Jázggz", "Warlock"), ("7–8", "Lamelol", "Paladin"),
    ],
    # finals duels vs other classes, mirrors excluded: (class, won, played, series W–L)
    "winrates": [
        ("Warlock", 26, 33, "13–3"), ("Shaman", 19, 30, "14–6"), ("Paladin", 16, 29, "9–7"),
        ("Druid", 12, 26, "7–8"), ("Priest", 9, 21, "6–8"), ("Hunter", 7, 18, "4–7"),
        ("Rogue", 5, 16, "3–7"), ("Warrior", 4, 15, "3–7"), ("Mage", 4, 16, "2–8"),
    ],
    "why": "Soul Link is a 21-point talent in Forever, so it's live at 30; every lock finalist ran 21 in Demo. All four were Undead (Will of the Forsaken vs Fear).",
    "story": "Oddwaffletv won two tiebreakers to qualify, opened as the 31st seed, dropped to the lower bracket, then knocked out five players. Nine matches in one day for 4th.",
    "prizes": "$50,000 champion; $5,555 to the top finisher of each class. The four Mages tied and split theirs.",
    "caveat": "Level-30 1v1 duels on the beta. Not level-60 battlegrounds.",
}

# ------------------------------------------------------------------ FAQ
FAQ = [
    ("Do I need to buy anything?", "No. An active WoW subscription or game time includes Forever. The Skyborne packs are optional (the Skyborne race needs Heroic or higher)."),
    ("Which server do I pick?", "There are no servers. Pick the **PvP** ruleset and **Horde**. Everyone on PvP in your region shares one world."),
    ("Can I make an Alliance alt?", "Not on the PvP ruleset; it locks your account to one faction there. You can on Normal or Roleplay, but you can't group across rulesets."),
    ("What's a PvP ruleset?", "Players from the other faction can attack you out in the world. It's part of the fun; travel in groups."),
    ("Is this retail or Classic?", "Neither. It's a third version of WoW: the classic-era world with new zones, dungeons, systems and a permanent level 60 cap."),
    ("When does it launch?", "Wed, Nov 4: 3 PM PST · 5 PM CST · 6 PM EST · 23:00 UTC."),
    ("When do raids open?", "Wed, Dec 9: 3 PM PST · 5 PM CST · 6 PM EST · 23:00 UTC. Barrow Deeps (10-player), Hyjal Summit (20-player) and Onyxia's Lair (40-player, with its classic attunement)."),
    ("Is there arena?", "No arena or rated PvP announced. PvP is battlegrounds and world PvP with Honor and Rank Points."),
]


# ======================================================================= 1.1.2: fuller vets lines + deep dives
# Same facts as above, written to explain why each change matters instead of listing it.
_VETS_LONG = {
    9: ("There are no realm lists in Forever. Each ruleset (Normal, PvP, Roleplay, Roleplay-PvP) is one big shared world per region, "
        "and Blizzard splits it into layers when it gets crowded so busy zones stay playable. On the PvP ruleset your whole "
        "account is locked to one faction, and Blizzard pauses new characters for an overloaded faction (Horde on PvP hit it on launch night), so "
        "creation limits only ever block *new* characters. There's no "
        "grouping across rulesets and no character transfers at launch, so wherever your first character lands is where your "
        "friends need to be. Hardcore arrives later as its own ruleset, and a Hardcore character that dies can move to another "
        "ruleset, PvP included."),
    8: ("With realms gone, names are unique across your whole region instead of per server. That's why Forever uses a first + "
        "last name pair: lots of people can be \"Thrall,\" but only one can be \"Thrall Stormcaller.\" Reservation opens Oct 27 "
        "at 1 PM Pacific and runs through Nov 3. It needs a Skyborne pack, is tied to the account that bought it, and gives you "
        "**3 names across all rulesets**, so spend them on the characters you'll actually play. On PvP, Blizzard may briefly "
        "pause character creation for whichever faction gets too big (Season of Discovery did this), which is one more reason "
        "to lock in your Horde name early."),
    7: ("Forever doesn't just replay the 2004 map. **Zephras Isle** (1–12) is the Skyborne start. **Riverglades** (~35–45) fills "
        "the Eastern Kingdoms coast between Redridge, Burning Steppes, the Badlands and Swamp of Sorrows with 150+ quests and an "
        "outdoor dungeon, giving mid-30s players somewhere fresh when the old zones run dry. **Shen'dralas** finally opens the "
        "ruins between Mulgore and Desolace, tied into Maraudon and Razorfen Downs. **Mount Hyjal** is the endgame zone: "
        "Darkwhisper Gorge, the Hyjal Summit raid, and one of three entrances to Barrow Deeps."),
    6: ("Nine new dungeons fill gaps the original leveling path never covered. The first two are faction-flavored: Horde sneak "
        "into **Hall of Thanes** (13–18) under Ironforge, while Alliance sneak into the **Ruins of Lordaeron** (15–20). The "
        "middle stretch gets Whelgar's Excavation, City of Dalaran and Drowned City, and **Krol'dok Stronghold** (40–55) is an "
        "outdoor dungeon with an unusually wide level range. Endgame adds Alcaz Prison, Blackmaw Hold and Shaper's Terrace. "
        "Higher-level party members reduce everyone's kill XP, so these are best run with people near your level."),
    5: ("The Skyborne are Highborne exiles tied to Skywall who chose a side rather than being born into one. Horde Skyborne work "
        "with the Earthen Ring, which is how they unlock **Shaman**; Alliance Skyborne side with the Kirin Tor and unlock "
        "**Mage**. Either way they can also be Warriors, Hunters, Rogues or Druids, with druid forms of their own. Their "
        "racials lean mobile: **Wind Blessed** gives 2% haste and **Walk on Air** is on a 90-second cooldown. They start on "
        "Zephras Isle (1–12) and require the Skyborne Heroic Pack or higher."),
    4: ("PvP progress uses two separate currencies. **Honor** is what you spend on gear (a blue PvP set and an epic one), and "
        "Blizzard normalized Honor across battlegrounds so you're not stuck farming Alterac Valley. **Rank Points** climb a "
        "14-rank personal track with a **weekly cap**, so a few battlegrounds every week beats one exhausting weekend, and nobody "
        "needs to share an account to hold a rank. Ranks reset each season, and weekly tasks add bonus points plus Legacy "
        "Points. The new 15v15 **Darkspear Islands** (30–60) has four capture points and a center flag you score at a base you "
        "own; first to 2,000 wins. No arena or rated PvP is announced."),
    3: ("**Camping** turns professions into group buffs. Each profession has camp items that unlock at skill 20, 140 and 300, "
        "and the Leatherworking Camp Tent tops up rested XP by 5% of a level for everyone sitting nearby. Camp buffs don't stack with matching class "
        "buffs, so they shine when your group is missing a class. **Legacy** is account-wide progress: every character that "
        "finishes 1–60 unlocks perks for your alts, shared across rulesets except Hardcore. Transmog is opt-in, HD vs. classic "
        "models is a toggle, controllers are supported, and there's still no flying or level scaling, so zones stay as "
        "dangerous as they were built."),
    2: ("The first raids open **Dec 9**, about five weeks after launch, which is roughly how long a steady player needs to hit "
        "60 and gear up. **Barrow Deeps** is a 10-player raid in a night elf prison; **Hyjal Summit** is a 20-player raid where "
        "Archimonde fell. ||Rumor has it Barrow Deeps once held a certain infamous "
        "demon hunter.|| Molten Core and the other original raids stay locked because the story is set before they opened. "
        "Hardcore arrives on Feb 4, 2027, and major updates are planned for spring and summer 2027, including a \"revamped iconic "
        "raid.\""),
    1: ("Beta and stress-test characters are wiped, so everyone starts fresh. Expect queues and layering on launch night: group "
        "up with friends early so the game puts you on the same layer. Once you're in, set your hearthstone at a quest hub, grab every flight path "
        "you pass, and learn Cooking early so you can use campfires."),
    0: ("Servers open at the same moment worldwide. Starting zones will be packed, and only the first player or group to tag a "
        "mob gets credit, so group up with people hunting the same thing instead of racing them. Do \"The Great Outdoors\" "
        "around level 5 to learn camping, and pick up two gathering professions early: they'll pay for your level-40 mount "
        "(about 100 gold)."),
}
for _k, _v in _VETS_LONG.items():
    RUNDOWNS[_k]["vets"] = _v

DEEP_DIVES.update({
    9: ("Rulesets in practice", [
        "**Four rulesets at launch: Normal, PvP, Roleplay and Roleplay-PvP.** Hardcore comes later. Each one is a single huge world for your region, split into layers when it's busy, so you'll keep seeing the same community instead of being scattered across realms.",
        "**PvP locks your account to one faction.** The first character you make on PvP decides it. Normal and Roleplay don't lock you, so that's where Alliance alts go.",
        "**No cross-ruleset grouping, no transfers at launch.** You can't run a dungeon with a friend on another ruleset, and character transfers aren't available at launch, so agree on PvP Horde before anyone logs in.",
        "**Some progress follows you everywhere.** Collections and Legacy points are shared across rulesets (except Hardcore), so time on an alt elsewhere isn't wasted.",
        "**Hardcore has an escape hatch.** If a Hardcore character dies, it can transfer to another ruleset, including PvP.",
        "**Faction balance is enforced.** Blizzard pauses new characters for an overloaded faction on PvP. Horde hit the lock on launch night, and it switches on and off as the split evens out. Characters that already exist are never affected.",
    ]),
    8: ("Name reservation checklist", [
        "**When:** Oct 27 at 1 PM Pacific (3 PM Central) through Nov 3. The bot pings 30 minutes before it opens and again when it's live.",
        "**Who:** owners of a Skyborne pack. It's tied to the Battle.net account that bought it, so reserve on the account you'll play.",
        "**How many:** 3 names total, across all rulesets. Two PvP characters leaves room for just one Normal or Roleplay name.",
        "**How names work:** first + last name, unique across the region. If your first name is taken, change the surname, not the spelling; \"Grommash Ashfall\" ages better than \"Grommashh.\"",
        "**Order matters on PvP:** make your Horde character first so the faction lock goes the right way.",
        "**No guarantees:** it's first come, first served. Have two or three combos ready before 3 PM Central.",
    ]),
    7: ("Zone guide", [
        "**Zephras Isle (1–12):** the Skyborne starting island. Highborne exiles made a pact with the wind spirits here, and it's where Skyborne learn their class before joining the wider world.",
        "**Riverglades (~35–45):** the Eastern Kingdoms east coast, between Redridge, Burning Steppes, the Badlands and Swamp of Sorrows. It has 150+ quests about everyday frontier life, and it's home to Krol'dok Stronghold.",
        "**Shen'dralas:** the ruins players have stared at between Mulgore and Desolace for twenty years, now open, with the Shen'dralar, Gordunni and Magram, and ties to Maraudon and Razorfen Downs.",
        "**Mount Hyjal (endgame):** Darkwhisper Gorge, the Hyjal Summit raid, and one of three entrances to Barrow Deeps. Expect to spend a lot of time here at 60.",
        "**Why it matters:** with more zones in the 30–50 range, the classic mid-level slump (and the crowding that comes with it) should be much lighter.",
    ]),
    6: ("Dungeon tips", [
        "**Build a balanced group:** one tank, one healer, three damage dealers. Talk before you pull. A 10-second plan saves a 10-minute run back from the graveyard.",
        "**Mind the level spread:** higher-level members reduce everyone's kill XP, so for leveling, run with people within a few levels of you.",
        "**Faction sneak-ins:** Horde have to sneak into Hall of Thanes under Ironforge; Alliance sneak into the Ruins of Lordaeron. Expect enemy-faction territory on the way in.",
        "**Krol'dok Stronghold (40–55)** is outdoors and changes at night, when cultists start chanting. It's a great place to camp with a group for a while.",
        "**Alcaz Prison (48–53)** is enterable for the first time ever: Defias against naga, in the prison where King Varian was said to have been held.",
        "**Endgame pair:** Blackmaw Hold (55–60, Azshara) and Shaper's Terrace (58–60, Un'Goro) are where you'll gear up for Dec 9.",
    ]),
    5: ("Skyborne for Horde", [
        "**Lore:** Highborne exiles tied to Skywall who allied with the wind spirits and later chose a faction. On Horde they work with the Earthen Ring.",
        "**Classes:** Shaman (Horde-only for Skyborne), plus Warrior, Hunter, Rogue and Druid. Druids get Skyborne-specific forms.",
        "**Racials:** Wind Blessed (2% haste), Walk on Air (90-second cooldown), plus Skysight and Read Leyline, both castable while moving.",
        "**Start:** Zephras Isle, levels 1–12, with its own story before you reach Kalimdor or the Eastern Kingdoms.",
        "**Mounts:** Galestriders from Genn Fairweather at Fairweather Stables on Zephras Isle.",
        "**Requirement:** the Skyborne Heroic Pack or higher.",
    ]),
    4: ("PvP deep dive", [
        "**Darkspear Islands:** 15v15 for levels 30–60, off the coast of Dustwallow Marsh. Four capture points earn steady points, and a center flag scores bonus points when you carry it to a base you hold. First to 2,000 wins.",
        "**Where to queue:** a battlemaster in any capital or the Barrens, or the Darkspear Raiders base at Merchant Coast, which has a portal straight in.",
        "**Darkspear reputation:** earns vendor trinkets, rings, cloaks, weapons and armor. Turn in Marks of Honor for rep, and Exalted unlocks a tabard questline.",
        "**Honor vs. Rank Points:** Honor is spending money (a blue PvP set and an epic set). Rank Points climb your rank. Honor is normalized across battlegrounds, so play the one you enjoy.",
        "**Weekly cap:** Rank Points cap each week and ranks reset each season. A few games every week beats marathons. Weekly tasks give bonus Honor, Rank Points, and sometimes a Legacy Point.",
        "**Rank rewards:** 2 trinket · 3 cloaks · 4 necklace · 5 combat potions · 7 battle standard · 9 epic boots token · 11 mounts · 14 epic weapons.",
    ]),
    3: ("Camping and leveling speed", [
        "**Start early:** learn Cooking (the Basic Campfire comes at skill 1) and do \"The Great Outdoors\" around level 5. A Basic Campfire needs Simple Wood and Flint and Tinder.",
        "**Campfires grow with Cooking:** skill 1 holds 3 camp items, 90 holds 5, and 200 holds 10. Each player can add one item, so camp with friends.",
        "**Best items for leveling:** the Leatherworking Camp Tent (rested XP worth 5% of a level for you and anyone sitting nearby, once an hour) and the Cozy Sleeping Bag (up to +3% XP, and lying on it counts as a rested area while you're logged out).",
        "**How rested XP works:** it doubles kill XP (not quest XP) and builds 5% of a level every 8 hours you're resting, up to 150% of a level.",
        "**Food matters:** Well Fed adds +5% kill XP for about 15 minutes.",
        "**Other camp buffs:** Mining (melee attack power), Skinning (crit), Herbalism (intellect), Engineering (a repair vendor), Fishing (8% stats). None stack with matching class buffs.",
    ]),
    2: ("Gearing toward Dec 9", [
        "**The raids:** Barrow Deeps (10-player), Hyjal Summit (20-player) and Onyxia's Lair (40-player).",
        "**Consumables win raids:** an Alchemist and an Herbalist in your group keep everyone in potions, and camps fill in buffs for missing classes.",
        "**Gold plan:** Journeyman Riding is 1,000 gold at 60, and epic mounts are 200 gold each. Start saving while leveling.",
        "**Discounts stack:** Honored with your home faction is 10% off riding and mounts, and the Bartering Legacy talent adds up to 10% off mounts.",
        "**Free mounts:** Warlocks get a free level-40 Summon Felsteed quest, and Horde Paladins have their own mount quest.",
        "**Dungeons to farm:** Blackmaw Hold and Shaper's Terrace are the 55–60 dungeons to target first.",
    ]),
    1: ("Launch-night game plan", [
        "**Before 5 PM Central:** sub or game time active, game pre-installed from the Battle.net dropdown, and your reserved name ready.",
        "**Character creation:** PvP ruleset, then Horde, then your character. Make this one before any alt so the faction lock is right.",
        "**Group up immediately:** the game puts groups on the same layer, so invite your friends before you leave the starting area.",
        "**Mob tagging:** only the first player or group to hit a mob gets credit. Grouping is faster than competing.",
        "**Early wins:** set your hearthstone at a hub, take every flight path, learn Cooking for campfires, and pick a gathering profession for gold.",
    ]),
    0: ("First hour checklist", [
        "**Flight paths and hearthstone:** click every flight master you pass; long routes only work if you've unlocked the stops in between.",
        "**Camping:** do \"The Great Outdoors\" around level 5 and learn Cooking.",
        "**Gold:** two gathering professions (like Herbalism and Mining) pay for your level-40 mount.",
        "**Spells:** visit your class trainer every couple of levels. New spells are easy to forget.",
        "**PvP awareness:** on the PvP ruleset, Alliance can attack you anywhere outside cities. Travel with friends in contested zones.",
    ]),
})


# ======================================================================= 1.1.2: "do this → benefit" format
# Pro tips and deep dives lead with an action, then the payoff.
PRO_TIPS.update({
    9: "**Treat your first level 60 as an investment, even on an alt ruleset** → every 1–60 finish unlocks Legacy perks for all your alts, and Legacy is shared across Normal, PvP and Roleplay, so a Normal-ruleset character still powers up your PvP account.",
    8: "**Pick one surname and use it for your whole roster** → names only have to be unique as a first + last pair, so a shared \"family name\" is easier to claim than a rare first name, and guildies can spot your alts at a glance.",
    7: "**Plan to head to Riverglades in your mid-30s** → 150+ fresh quests built for 35–45, right when the classic zones start running dry.",
    6: "**Run dungeons with people within a few levels of you** → kill XP in dungeons is 50% higher since Nov 8, and a high-level party member would cut it for everyone. Quest turn-ins stay full value either way.",
    5: "**Pick Skyborne if you want a Horde Shaman with built-in mobility** → Wind Blessed haste and Walk on Air on a 90-second cooldown, on a class the Horde already loves.",
    4: "**Capture bases first in Darkspear Islands, then run the flag to a base you hold** → steady points from the bases, plus a flag that actually scores instead of getting stuck.",
    3: "**Put down a Cozy Sleeping Bag before you log out in the field** → it counts as a rested area, so you keep earning rested XP overnight.",
    2: "**Start saving gold now, even while leveling** → 1,000g Journeyman Riding at 60 won't stall your gearing for Dec 9 raids.",
    1: "**Quest with friends instead of having a higher-level friend kill things for you** → quest XP isn't reduced by grouping, but kill XP is.",
    0: "**Group up with people hunting the same mobs** → shared tags mean everyone gets credit instead of racing for kills in packed starting zones.",
})

DEEP_DIVES.update({
    9: ("Rulesets in practice", [
        "**Locked out of Horde on NA PvP? Plan for it to stay hard for a while** → since Nov 10 Blizzard limits the bigger faction by the region's overall split, not hour-to-hour counts, and Horde is that side on NA PvP. Characters you already have are never blocked.",
        "**Level an alt on Normal or Roleplay guilt-free** → collections and Legacy points are shared across rulesets (except Hardcore), so that time still powers up your PvP account.",
        "**If a friend \"vanishes\" in a busy city, invite them** → the world is split into layers when crowded, and grouping pulls you onto the same one.",
        "**Treat Hardcore as a free second shot when it arrives** → a Hardcore character that dies can transfer to another ruleset, PvP included, so a death isn't the end of that character.",
        "**Don't count on a transfer to fix a mistake** → there's no cross-ruleset grouping and no character transfers at launch, so double-check the ruleset at character creation.",
    ]),
    8: ("Name reservation checklist", [
        "**Be online at 3 PM Central on Oct 27** → the best names go first, and it's first come, first served. The bot posts a heads-up 30 minutes before.",
        "**Reserve on the account you'll actually play** → the reservation is tied to the Battle.net account that bought the Skyborne pack.",
        "**Spend your 3 names on launch characters** → the 3 are shared across all rulesets, so two PvP names leaves just one for Normal or Roleplay.",
        "**If a first name is taken, change the surname, not the spelling** → names are first + last and unique per region, and \"Grommash Ashfall\" ages better than \"Grommashh.\"",
        "**Use one surname across your roster** → only the full name has to be unique, so a shared \"family name\" is easy to claim and makes your alts recognizable.",
    ]),
    7: ("Zone guide", [
        "**Level a Skyborne on Zephras Isle (1–12)** → a whole starting story of Highborne exiles and wind spirits before you reach the main continents.",
        "**Head to Riverglades around 35** → 150+ new quests on the Eastern Kingdoms coast and the outdoor dungeon Krol'dok Stronghold, so you skip the classic mid-level slump.",
        "**Explore Shen'dralas** → the ruins between Mulgore and Desolace are finally open, with links into Maraudon and Razorfen Downs.",
        "**Set up camp in Mount Hyjal at 60** → it holds Darkwhisper Gorge, the Hyjal Summit raid, and an entrance to Barrow Deeps, so it'll be your endgame home.",
    ]),
    6: ("Dungeon tips", [
        "**Bring one tank, one healer and three damage dealers, and talk before you pull** → a 10-second plan beats a 10-minute run back from the graveyard.",
        "**Group with people within a few levels of you** → higher-level members reduce everyone's kill XP.",
        "**Travel to Hall of Thanes as a group** → Horde have to sneak in under Ironforge, through Alliance territory.",
        "**Camp a night at Krol'dok Stronghold (40–55)** → it's outdoors, it changes at night when the cultists start chanting, and the wide level range keeps it useful for a long time.",
        "**Go see Alcaz Prison (48–53)** → it's enterable for the first time ever, Defias against naga, in the prison where King Varian was said to be held.",
        "**Farm Blackmaw Hold and Shaper's Terrace at 55–60** → they're your best gear sources before Dec 9 raids.",
    ]),
    5: ("Skyborne for Horde", [
        "**Roll Skyborne on Horde if you want Shaman** → Horde Skyborne work with the Earthen Ring, which unlocks Shaman for them.",
        "**Pick Skyborne for a mobile character** → Wind Blessed gives 2% haste, Walk on Air is on a 90-second cooldown, and Skysight and Read Leyline can be cast while moving.",
        "**Try a Skyborne Druid** → you get druid forms built just for the race.",
        "**Buy your mount from Genn Fairweather on Zephras Isle** → Galestriders are sold there, at Fairweather Stables.",
        "**Get the Skyborne Heroic Pack or higher** → it's required to play the race.",
    ]),
    4: ("PvP deep dive", [
        "**Queue from the Darkspear Raiders base at Merchant Coast** → there's a portal straight into Darkspear Islands. Battlemasters in the capitals and the Barrens work too.",
        "**Hold bases, then carry the center flag to one you own** → the four bases earn steady points, the flag scores bonus points, and first to 2,000 wins.",
        "**Turn in Marks of Honor for Darkspear reputation** → it unlocks vendor trinkets, rings, cloaks, weapons and armor, and Exalted opens a tabard questline.",
        "**Play whichever battleground you enjoy** → Honor is normalized across battlegrounds, so there's no penalty for skipping Alterac Valley.",
        "**Play a few games every week instead of marathons** → Rank Points have a weekly cap, so consistency beats grinding. Weekly tasks add bonus Honor, Rank Points and Legacy Points.",
        "**Aim for rank 2 first** → that's the PvP trinket. Later ranks unlock cloaks (3), a necklace (4), mounts (11) and epic weapons (14).",
    ]),
    3: ("Camping and leveling speed", [
        "**Learn Cooking early** → the Basic Campfire comes at skill 1, and every camp buff is built on a campfire.",
        "**Level Cooking to 90, then 220** → your campfire holds 5, then 10 camp items instead of 3 (the Expert kit is learned at 200 but placed at 220).",
        "**Camp with friends** → each player adds one item, so a group fire stacks more buffs.",
        "**Grab a Leatherworking Camp Tent** → it tops up rested XP by 5% of a level for you and anyone sitting nearby, once an hour.",
        "**Log out on a Cozy Sleeping Bag** → it counts as a rested area, so you earn rested XP while offline, which doubles your kill XP when you're back.",
        "**Eat Well Fed food before a grind** → +5% kill XP for about 15 minutes.",
    ]),
    2: ("Gearing toward Dec 9", [
        "**Save 1,000 gold by 60** → that's Journeyman Riding, and epic mounts are 200 gold each.",
        "**Get Honored with your home faction** → 10% off riding and mounts. Add the Bartering Legacy talent for up to another 10% off mounts.",
        "**Have an Alchemist and an Herbalist in your group** → steady potions are what win early raids.",
        "**Use camp buffs to cover missing classes** → they don't stack with matching class buffs, but they fill gaps.",
        "**Play Warlock or Horde Paladin for a free mount** → Warlocks get a free level-40 Summon Felsteed quest, and Horde Paladins have their own.",
    ]),
    1: ("Launch-night game plan", [
        "**Pre-install tonight from the Battle.net game version menu** → you're not stuck downloading at 5 PM.",
        "**Learn First Aid in your first few levels** → bandages from the cloth you're already looting cut your downtime between pulls, on any class.",
        "**Invite your friends before you leave the starting area** → groups land on the same layer, so you can actually see each other.",
        "**Group with strangers hunting the same mobs** → only the first group to tag gets credit, so groups level faster than solo racers.",
        "**Set your hearthstone at a hub, take every flight path, and learn Cooking** → faster travel and campfires from day one.",
    ]),
    0: ("First hour checklist", [
        "**Click every flight master you pass** → long flights only work once you've unlocked the stops in between.",
        "**Do \"The Great Outdoors\" around level 5** → it walks you through campfires and camp buffs.",
        "**Pick two gathering professions, like Herbalism and Mining** → they pay for your level-40 mount, about 100 gold.",
        "**Visit your class trainer every couple of levels** → new spells are easy to miss.",
        "**Take the starter profession quest** → it hands you Mining, Skinning or Herbalism plus 2 free skill points, a head start on your mount gold.",
    ]),
})


# ------------------------------------------------------------------ 1.5: more depth
# Sources (Oct 27): Blizzard "How PvP Progression in WoW: Forever Works" (Oct 7) and the Legacy System
# article; Warcraft Tavern guides to Professions, Legacy and Camping. Faction-neutral throughout.
# Perk numbers come from beta and can change, so tips name perks without quoting their values.
# 1.8.1 tips pass: every tip reads "**do this** → why", duplicates merged (rested XP, Well Fed, camp buffs,
# recipe tracking, reagent bags), best tips first (Brief shows the first 3, More detail the first 4),
# and faction-specific tips say which faction they're for. No new facts; same sources as above.
TIPS["leveling"] = [
    "**Log out in an inn, a city or on a Cozy Sleeping Bag** → you build rested XP, which doubles your kill XP until it runs out.",
    "**Eat cooked food before a long quest session** → Well Fed gives +5% kill XP for about 15 minutes, on top of camp and sleeping-bag buffs.",
    "**Quest with friends freely** → grouping doesn't reduce the XP you get for turning in quests.",
    "**Skip skull mobs, and move on once things turn gray** → skulls are 5+ levels above you, and mobs or quests 5+ below you give nothing.",
    "**Check the nameplate before you pull** → a gray one means someone else tagged it first, and only they get credit.",
    "**Plan your first Legacy Point for level 25** → that's when most players unlock the Legacy System (Y) and its account-wide perks.",
    "**Need a break from your main? Level another class to 25** → Legacy gives a point for reaching 25, 45 and 60 on every class, and it all feeds your account.",
]
TIPS["pvp"] = [
    "**Play a few battlegrounds every week instead of one huge weekend** → Rank Points have a weekly cap.",
    "**Aim for Rank 2 early** → that's where the PvP trinket unlocks.",
    "**Check the PvP tab on your character pane (C)** → it shows your rank, your Rank Points and which rewards you can buy right now.",
    "**Do your Field of Honor journey tasks every week** → they pay Honor and Rank Points, and three per season also give a Legacy Point.",
    "**Buy the blue Honor set first, then look for Emboldened Seals** → the epic set is your blue piece plus a seal, and seals have rank requirements.",
    "**Queue on a battleground's holiday week** → holiday-week battlegrounds give bonus Honor and Rank Points.",
    "**Play the battleground you actually enjoy** → Honor rates were evened out, so Alterac Valley isn't the only efficient pick anymore.",
    "**Travel in groups through contested zones on the PvP ruleset** → the other faction can attack you anywhere outside cities.",
    "**In Darkspear Islands, carry the center flag to a base your team holds** → that's how you score. The map has four bases and the flag in the middle.",
    "**Head to the Darkspear Raiders base at Merchant Coast in Dustwallow Marsh** → that's where you queue for Darkspear Islands.",
    "**Playing Undead (Horde)? Save Will of the Forsaken for the big one** → it breaks Fear, Charm and Sleep.",
]
TIPS["camping"] = [
    "**Learn Cooking before you head out** → the Basic Campfire comes at skill 1, and every camp buff needs a fire nearby.",
    "**Pack Flint and Tinder and some Simple Wood** → a Basic Campfire needs only Cooking 1, holds 3 camp items and burns for about 10 minutes.",
    "**Sit (/sit) at the camp for a full minute** → camp buffs only kick in after you've rested there for a minute.",
    "**Camp with friends: add your item, then let them add theirs** → each character places one camp item (then waits an hour), but everyone at the camp shares every buff.",
    "**Pick camp items your group's classes don't already cover** → camp buffs are a bit weaker than class buffs and don't stack with them.",
    "**Bring a Leatherworker's Camp Tent** → everyone sitting nearby gets rested XP worth 5% of a level, once an hour.",
    "**Ask your Engineer for a Repair Bot** → the second-tier Engineering camp item works as a repair vendor in the middle of nowhere.",
]
TIPS["professions"] = [
    "**Do the starting-zone profession quest** → it hands you a book for Mining, Skinning or Herbalism plus 2 free skill points.",
    "**Pick two primary professions, then add Cooking, First Aid and Fishing** → those three don't use up a primary slot.",
    "**Watch the colored arrows on nodes and recipes** → orange, yellow, green and gray show your skill-up chance before you spend materials.",
    "**Track a recipe while you farm (K opens professions)** → it turns into a shopping list in your objectives.",
    "**Grab an early reagent bag** → it gets its own slot, separate from your five normal bags. Small gathering bags drop early, and Tailors can make a 6-slot Linen Reagent Bag.",
    "**Find the special Artisan trainer at level 35** → regular trainers stop at Expert, and Artisan takes you from 225 to 300.",
    "**Think twice before dropping a profession** → unlearning wipes all progress, and you start over from 1.",
    "**Playing Tauren (Horde)? Take Herbalism anyway** → Tauren can pick herbs without it, and get double herbs with it.",
]
TIPS["travel"] = [
    "**Click every flight master you pass** → long routes need the stops in between.",
    "**Playing a Shaman or Druid? Use your travel form** → you get it well before the level-40 mount.",
    "**Make friends with a Mage or Warlock** → otherwise crossing continents means zeppelins or boats.",
    "**Pick up Frequent Flier in your Legacy tree if you fly a lot** → it makes flight paths cheaper and faster.",
    "**Take The Quick and the Dead if you die a lot** → your ghost runs faster, and your helpful spells cost nothing for a minute after you come back.",
]
TIPS["gold"] = [
    "**Pick two gathering professions while leveling** → you sell what you pick up along the way, and that pays for your mount at 40.",
    "**Sell your gray items to any vendor** → it's free gold, and it clears bag space.",
    "**Take Reagent Economy in the Legacy Resourcefulness tree** → your class abilities stop needing vendor reagents, which adds up fast on reagent-heavy classes.",
    "**Look at Bartering in the Legacy Professions tree** → it lowers vendor prices on everything you buy.",
    "**Use an Engineer's Reagent Bot at camp** → you can buy reagents and sell loot without riding back to town.",
]
TIPS["legacy"] = [
    "**Open the Legacy System with Y** → it unlocks with your first Legacy Point, usually at level 25. Hitting 150 in a crafting profession or exploring the whole map works too.",
    "**Spend points with your main in mind** → each character can spend up to 16 points at launch across three trees: Professions, Adventure and Resourcefulness.",
    "**Clear one dungeon from each difficulty group** → finishing a Novice, an Experienced and a Master dungeon is worth a Legacy Point each.",
    "**Level a crafting profession to 150, 225 and 300** → each milestone is a Legacy Point, and there are 18 to collect across six crafting professions.",
    "**Grab Talented in the Adventure tree on new alts** → your talent points start arriving before level 10.",
    "**Pick Well Rested if you play in short sessions** → you build rested XP faster and can bank more of it.",
    "**Planning to try Hardcore? Earn your shared Legacy Points there** → any challenge that also exists on other rulesets pays out on those too, while points from Normal, PvP or Roleplay don't carry into Hardcore.",
]

DEEP_DIVES["legacy"] = ("The Legacy System", [
    "**What it is:** Forever's replacement for achievements. 65 challenges, each worth one Legacy Point, earned across your whole Battle.net account.",
    "**Unlock:** your first point, usually at level 25. 150 in a crafting profession or exploring the entire world map also counts. Open it with **Y**.",
    "**Spending:** each character can spend up to 16 points at launch across three trees: Professions, Adventure and Resourcefulness.",
    "**Where points come from:** Classes 27 (levels 25, 45 and 60 on all nine) · Tradeskills 18 · PvP 12 · Dungeons 3 · Raids 3 · Adventure 2.",
    "**Rewards:** points also unlock account-wide cosmetics. At launch: a Replica Ironforge Air Rifle toy, a Spectral Bear Cub pet, a Spectral Bear Tabard and the Reins of the Spectral Bear mount.",
    "**Hardcore:** points from challenges shared with other rulesets count there too, but not the other way around. The 12 Hardcore-only points at launch stay in Hardcore.",
])
DEEP_DIVES["camping"] = ("Camping 101", [
    "**Light a fire:** Cooking plus Flint and Tinder and wood. Basic Campfire (Cooking 1, 3 items) · Journeyman (Cooking 90, 5 items) · Expert (Cooking 220, 10 items). Each burns for about 10 minutes.",
    "**Add items:** every profession crafts three camp items. Each character can place one per camp (then waits an hour), and anyone can add to the same fire.",
    "**Get the buff:** sit within range for at least a minute. Buffs from different items combine into one Camp Benefits buff.",
    "**What they do:** stat buffs a bit weaker than class buffs (they don't stack with them), plus utility: the Leatherworking Camp Tent gives rested XP, Engineering bots sell reagents and repair, and Herbalism and Mining can grow nodes.",
    "**Cozy Sleeping Bag:** earned through a quest chain across both continents. It stacks with camp buffs, and you can eat cooked food on it for even more XP.",
])
POST_LAUNCH_TOPICS += ["legacy", "camping"]

# ------------------------------------------------------------------ 1.12: raids and beyond
RAIDS_SHORT = "Barrow Deeps (10), Hyjal Summit (20) and Onyxia's Lair (40)"
DEEP_DIVES["raids"] = ("Raid night", [
    "**Three raids, unlocked Dec 9 at 3 PM PST (5 PM CST):** Barrow Deeps (10 players), Hyjal Summit (20) and the returning Onyxia's Lair (40).",
    "**Barrow Deeps' last three bosses** are behind the Brooch of the Wardens: the first five bosses drop its fragments, and it also needs Watchers reputation (Blizzard hasn't said how much).",
    "**Weekly reset:** every raid, Onyxia included, resets Tuesdays at 7 AM PST in the Americas and Wednesdays at 5 AM CET in Europe.",
    "**Hyjal Summit** is set after Archimonde's defeat. Blizzard hasn't said where Taldramir, Forever's first legendary, comes from.",
    "**Barrow Deeps** has three entrances: Mount Hyjal, Winterspring and Blackmaw Hold. Use whichever is closest to your group.",
    "**Onyxia's Lair** keeps its classic attunement: the **Drakefire Amulet** quest chain. Start it before raid night, not on it.",
    "**Legacy Points:** clearing Onyxia, all 13 Hyjal Summit bosses and all 8 Barrow Deeps bosses each earn one.",
    "**Who you'll fight:** Barrow Deeps has Chillhowl, Elder Tangleclaw, Khalith the Dreadspinner, the Well of Sorrow, Amethrax, Del'lynar Songwood, Ravus and Darlissa, Sonya Darkhallow and Umbrinoth. Hyjal Summit has 13 bosses, including the Ancient of Decay, the Council of Thorns and the Wild King.",
])
# Dec 9 itself is about raids; after that, raids join the rotation for good.
RAID_DAY_TOPIC = "raids"
LIVE_TOPICS = POST_LAUNCH_TOPICS + ["raids"]

DID_YOU_KNOW += [
    ("new", "Forever replaces achievements with the Legacy System: 65 challenges, each worth one account-wide point."),
    ("vet", "PvP Rank 11 unlocks mounts, and Rank 14 unlocks epic weapons."),
    ("vet", "Forever adds over 600 new recipes, mostly using materials from the original game."),
    ("new", "Every profession in Forever has its own crafting menu, even the gathering ones."),
    ("vet", "You can link a profession in chat to show off every recipe you know and what it needs."),
    ("new", "Exploring the entire world map earns a Legacy Point."),
    ("vet", "Shamans get three PvP gear sets in Forever: healer, melee and caster."),
    ("new", "Several players can add items to the same campfire, and everyone resting there gets every buff."),
    ("vet", "Each profession's top camp item is a full workstation, like the Fishing Hut or the Master Forge."),
]


# ------------------------------------------------------------------ 1.5: /dungeons
# Source: Blizzard's dungeon preview (news.blizzard.com/en-us/article/24301455), Oct 2026.
# (name, levels, where, note)
DUNGEONS = [
    ("Hall of Thanes", "13–18", "Beneath Ironforge, Dun Morogh",
     "Alliance walk in from their capital. Horde groups have to travel through Alliance territory."),
    ("Ruins of Lordaeron", "15–20", "The ruined city above the Undercity, Tirisfal Glades",
     "Horde walk in from the Undercity. Alliance groups have to travel through Horde territory."),
    ("Excavation Site", "24–29", "Whelgar's Excavation, Wetlands (near Thelgen Rock and Dun Algaz)",
     "Titan constructs guard a time-frozen dig site."),
    ("City of Dalaran", "28–33", "Alterac Mountains, in through the sewers",
     "Start with the quest from Emissary Jacques in Southshore (Alliance) or Magus Wordeen Voidglare in Tarren Mill (Horde)."),
    ("The Drowned City", "35–40", "Off the Stranglethorn Vale coast, west of Grom'gol",
     "Dive underwater to find the entrance. Bring water breathing if you have it."),
    ("Krol'dok Stronghold", "40–45", "Riverglades",
     "An ogre fortress kidnapping travelers. Pairs well with questing in Riverglades."),
    ("Alcaz Prison", "48–53", "Alcaz Island, off Dustwallow Marsh",
     "The Defias and naga fight over the prison, and some famous prisoners are inside."),
    ("Blackmaw Hold", "55–60", "Behind a sealed gate in Azshara", "A furbolg city falling to corruption."),
    ("Shaper's Terrace", "58–60", "Northern hills of Un'Goro Crater",
     "Gather Un'Goro power crystals before you go; the consoles inside use them."),
]
RAIDS_INFO = "**Raids unlocked Dec 9 at 3 PM PST (5 PM CST):** Barrow Deeps (10 players), Hyjal Summit (20 players) and the returning Onyxia's Lair (40 players)."


# ------------------------------------------------------------------ 1.5: /addons
# Sources (checked Oct 27): Kami-Labs' Forever addon directory (data as of Oct 20, beta build 1.60.1),
# Gfinity's CurseForge picks, AllThingsHow's manual install guide. Forever runs on the modern client,
# so Classic versions of addons don't load, and the combat log is closed to addons.
ADDON_PICKS = [
    ("Questie", "Quest givers, objectives and turn-ins on your map. Use the Forever version: it knows the new zones."),
    ("Leatrix Plus", "Dozens of small comforts: auto-repair, auto-sell grays, more camera zoom and more. Get the Forever edition."),
    ("OpenMap or Leatrix Maps", "A better world map. Pick one, not both: map addons conflict."),
    ("Baganator or Bagnon", "All your bags in one window, with search."),
    ("Auctionator", "Makes the Auction House usable. Pick this over TradeSkillMaster for now."),
    ("Deadly Boss Mods", "Boss warnings and timers, with modules for Forever's new dungeons."),
    ("Details!", "Damage and healing meter. It shows Blizzard's own numbers, since addons can't read the combat log."),
    ("BugSack", "Catches addon errors quietly instead of popping them up mid-fight."),
]
ADDON_BUILTIN = ("**Already in the game, no addon needed:** Edit Mode (move and resize your UI), the Cooldown Manager "
                 "(turn it on under Options → Gameplay Enhancements), a built-in damage meter and click casting.")
ADDON_AVOID = [
    "**WeakAuras** doesn't support Forever's client. The built-in Cooldown Manager covers most of what it did.",
    "**Classic versions of addons won't load.** Forever runs on the modern client, so grab the Forever or retail version.",
    "**Combat-log addons** (most old damage meters, OmniCC-style cooldown trackers, arena frames) can't read combat data in Forever.",
    "Run only **one** world map addon and **one** minimap addon at a time.",
]
ADDON_INSTALL = [
    "**Find your game folder:** open Battle.net, pick WoW: Forever, click the gear next to Play, then **Show in Explorer** (Finder on Mac).",
    "**Open Interface → AddOns** inside the Forever game folder. Create both folders if they're missing.",
    "**Download the addon** from CurseForge or Wago (choose *Download file* if you're not using an app), and unzip it.",
    "**Copy the addon folder** (not the zip) into AddOns, so you end up with `...\\Interface\\AddOns\\Questie`.",
    "**In game:** press Esc → AddOns, tick the addon, then click Reload UI. If it still doesn't show, restart the game.",
    "**Using the CurseForge app?** Pick World of Warcraft, then the Forever install if it's listed. If not, use the steps above.",
]


# 1.6.1: livelier did-you-knows: lore, history and dungeon trivia. Dungeon facts are from Blizzard's
# dungeon preview; lore is long-standing Warcraft canon. Also retire a few that just restate tips.
_DULL = {
    "Several players can add items to the same campfire, and everyone resting there gets every buff.",
    "Every profession in Forever has its own crafting menu, even the gathering ones.",
    "Controllers are officially supported in Forever.",
    "Honor gains are normalized across battlegrounds, so there's no reason to farm only Alterac Valley.",
}
DID_YOU_KNOW[:] = [x for x in DID_YOU_KNOW if x[1] not in _DULL]
DID_YOU_KNOW += [
    ("new", "In the original game, King Varian Wrynn was missing for years. In Forever, you'll find him as a prisoner in the new Alcaz Prison dungeon."),
    ("new", "Dalaran sat sealed under a violet dome for the entire original game. Forever finally lets you inside, through the sewers."),
    ("vet", "The Ruins of Lordaeron, the empty courtyard above the Undercity, are a full dungeon in Forever as the Forsaken try to reclaim them."),
    ("vet", "Hall of Thanes is the tomb of Ironforge's dwarven kings, and Dark Iron intruders have broken in."),
    ("new", "The Drowned City has no door: you dive underwater off the Stranglethorn coast, west of Grom'gol, to find it."),
    ("vet", "Shaper's Terrace is a titan facility in Un'Goro, and its consoles run on power crystals you gather in the crater."),
    ("vet", "Blackmaw Hold is a furbolg city hidden behind a sealed gate in Azshara, and the path inside may lead even deeper."),
    ("new", "Mount Hyjal was blocked off in the original game. Players spent years sneaking in through map exploits just to look around. In Forever, it's the endgame zone."),
    ("vet", "Krol'dok Stronghold's ogres kidnap travelers on the road, and the chanting only starts after dark."),
    ("new", "Original WoW launched on Nov 23, 2004. Forever launches on Nov 4, 2026, almost 22 years later."),
    ("vet", "Forever's 9 new dungeons span levels 13 to 60, so there's a new one to try at almost every stage of leveling."),
    ("vet", "Dalaran's starting quest depends on your faction: Southshore for Alliance, Tarren Mill for Horde. Those two towns were the site of a famous world PvP rivalry in the original game."),
    ("new", "You can earn Legacy Points without ever fighting: maxing crafting professions and exploring the whole world map both count."),
    ("vet", "One of the account-wide Legacy rewards is a mount: the Reins of the Spectral Bear."),
    ("vet", "Shen'dralas, the Highborne you met inside Dire Maul, finally get their own zone in Forever."),
]


# ======================================================================= 1.11: content pass
# Researched Oct 30, 2026. Blizzard first: Deep Dive recap (Sep 13), Legacy System (Sep 23), dungeon preview,
# PvP progression and Darkspear Islands posts (Oct 7), Shaman/Mage deep dive (Oct 7), beta development notes
# (Oct 1, Oct 15, Oct 26 racial pass). Then Warcraft Tavern, Wowhead, Kotaku, Method, PC Gamer.
# dm(...) = game files or beta-client numbers Blizzard hasn't announced (wowclassicforever.info client data,
# wago.tools community datamine, Playfulls' Oct 30 datamine, Method/Wowhead beta testing). Shown with a
# ⛏️ datamined label; /datamined off hides them.
DID_YOU_KNOW[:] = [x for x in DID_YOU_KNOW if not x[1].startswith("Shen'dralas, the Highborne")]  # lore link unconfirmed

TIPS["basics"] += [
    "**Turn on autoloot in the game settings** → you'll stop clicking every corpse twice.",
    "**Drag each new spell rank onto your action bar after training** → ranks are placed by hand, so it's easy to keep casting the weaker one.",
    "**Follow the yellow arrows on your minimap** → they point at your active quest's objective, so you spend less time searching.",
    "**Stay alert at every level on the PvP ruleset** → Blizzard has no protection planned for low-level players there.",
    "**Set aside gold for training every couple of levels** → class trainers charge for every new spell and rank, and it adds up before 40.",
]
TIPS["leveling"] += [
    "**Fight monsters your own level instead of easy green ones** → Blizzard cut the XP from green mobs compared to Classic, to balance the new food and camp buffs.",
    "**Pick up every dungeon quest before you zone in** → Blizzard moved most dungeon XP from kills into quest rewards.",
    "**Save rested bubbles for grinding, and quest when they run out** → rested XP doubles monster XP but does nothing for quest turn-ins.",
    "**Head to Riverglades in your mid-30s** → it's a brand-new zone with nearly 200 quests for both factions, plus Krol'dok Stronghold at 40–45.",
    "**Check out Shen'dralas, between Mulgore and Desolace** → it's one of Forever's new zones, with dozens of new quests.",
    "**Explore as you quest** → entering an area for the first time gives a little XP, and uncovering the whole map is a Legacy Point.",
    dm("**Look for the Cozy Sleeping Bag questline from about level 14** → the bag counts as a rested area out in the world, and its buff survives death."),
    dm("**Stack every XP buff at once** → rested XP, Well Fed and the sleeping bag's Well-Rested all applied together in the beta."),
]
TIPS["pvp"] += [
    "**Hit Rank 3 for the cloaks and Rank 4 for the necklace** → they're the first gear on the rank track, well before the epic tokens start at Rank 8.",
    "**Queue Darkspear Islands from level 30** → it's open to levels 30–60, 15 players a side, from any capital's battlemaster.",
    "**Do the Darkspear Islands reputation quests** → they pay Marks of Honor, and the rep vendor sells trinkets, rings, cloaks, weapons and armor.",
    "**Push your Darkspear Islands faction to Exalted** → it unlocks a short questline for that faction's tabard.",
    "**Playing Undead (Horde)? Don't count on Will of the Forsaken against Scatter Shot** → Blizzard made it unusable while you're Scatter Shotted.",
    dm("**Plan on about 10 weeks to reach Rank 14** → the weekly cap rises a step at a time, and the game files open Rank 14 in week 10."),
    dm("**Start battlegrounds at level 10** → the game files open Warsong Gulch at 10, Arathi Basin at 20 and Alterac Valley at 51."),
]
TIPS["camping"] += [
    "**Learn your profession's first camp item at skill 20** → every profession unlocks one at 20, from a trainer or a special NPC.",
    "**Level Cooking to upgrade your campfire** → a Journeyman Campfire holds 5 camp items and an Expert Campfire holds 10.",
    "**Camp somewhere out of the way on the PvP ruleset** → Blizzard warns that enemy players can find your camp.",
    dm("**No Paladin in the group? Bring a Fish Bowl** → the Fishing camp item gave +8% stats in the beta, standing in for Blessing of Kings."),
    dm("**Melee group? Ask your Miner for a Lodestone** → in the beta client it gives melee attack power, standing in for Blessing of Might."),
    dm("**Place a tier 2 camp item on top of your tier 1 item** → it keeps the original buff and adds utility, like the Engineer's Repair Bot."),
    dm("**Hunt camp blueprints in early dungeons** → in the beta, Deadmines bosses dropped the Anvil, Repair Bot and Cookie's Feast blueprints, and Lord Serpentis in Wailing Caverns dropped the Journeyman Campfire."),
    dm("**Herbalists, grow your own herbs** → the tier 2 Greenhouse grows herbs from seeds, and a Miner's Rock Garden spawns ore."),
]
TIPS["professions"] += [
    "**Pair your gathering and crafting professions** → Mining feeds Blacksmithing or Engineering, Herbalism feeds Alchemy, and Skinning feeds Leatherworking.",
    "**Train up at levels 10, 20 and 35** → Journeyman, Expert and Artisan raise your cap to 150, 225 and 300, once you have 50, 125 and 200 skill.",
    "**Gathering? Take Bountiful Harvest in the Legacy Professions tree** → it raises what you get from mining, herbs and skinning.",
    "**Level Cooking, First Aid and Fishing anyway** → secondary professions can't be unlearned, so there's no downside to leveling them.",
    "**Take a crafting profession to 300 for a title** → each one has a certification that unlocks a title, like Alchemist or Engineer.",
    "**Playing a Dwarf (Alliance)? Keep Find Treasure on** → it now runs alongside other tracking and can find extra items in most chests.",
    dm("**Engineers: sell your gadgets to everyone** → many new Engineering items shown at BlizzCon are Bind on Equip and don't need Engineering to use."),
]
TIPS["travel"] += [
    "**Use the Tanaris ship to reach Riverglades** → a Steamwheedle boat runs to Powderfuse Port, a neutral goblin town both factions can use.",
    "**Alliance: take the new Stormwind–Auberdine ship** → it links Stormwind straight to Darkshore, so Humans and Night Elves can meet early.",
    "**Alliance: ride the Menethil ship via Southshore** → it now runs Menethil → Southshore → Auberdine.",
    "**Horde: know your zeppelin towers** → Orgrimmar's are outside the main gate, Undercity's are north of the city, and Grom'gol's is inside the camp.",
    "**Playing Tauren (Horde)? Keep moving on foot** → Plainsrunning now builds up to +60% run speed, though it no longer speeds up your mount.",
    "**Playing Skyborne? Use your racial at an elemental convergence or ley line** → Skysight becomes +30% run speed (Horde) and Read Leyline +100% regen (Alliance) for an hour, through death.",
    "**Skyborne: take the skyboat when you finish Zephras Isle** → it carries you to Mulgore (Horde) or Dalaran (Alliance) to join the main world.",
    "**Playing a Druid? Use Teleport: Moonglade** → it gets you out of anywhere for free, with a flight master waiting when you land.",
    "**Paladins and Warlocks: do your class mount quest at 40** → Apprentice Riding comes free with it, so you skip the 100-gold mount bill.",
    dm("**Don't plan on another race's mount** → in the beta, you couldn't buy or ride one until Exalted with that race."),
    dm("**Grab the Riverglades flight paths** → the beta map has Rog'mar for the Horde and Farholde Keep for the Alliance."),
]
TIPS["gold"] += [
    "**Kill rare monsters whenever you see one** → Forever added hundreds of new rare drops and improved world-drop epics.",
    "**Playing Tauren (Horde)? Use Cultivation on every herb run** → its cooldown dropped to 15 minutes, and with Herbalism it doubles your herbs.",
    "**Check the Auction House before you vendor crafting materials** → profession demand usually makes them worth more than a vendor pays.",
    "**Sell consumables, not just raw materials** → potions, food and bandages get used up, so buyers keep coming back.",
    "**Level Fishing and Cooking and sell the food** → most cooked food in Forever gives stats, and some gives bonus XP, so levelers buy it.",
    dm("**Budget 100 gold for riding at 40 and 1,000 at 60** → in the beta your first mount came free with training; 40 is 60% speed and 60 is 100%."),
    dm("**Hit Honored with your home faction before buying riding** → the beta took 10% off riding and your race's mounts, and Legacy Bartering took up to 10% more off mounts."),
    dm("**Skip extra mount colors early** → each one cost 20 gold in the beta, and your first mount is already included."),
    dm("**Bring gold to Powderfuse Port's Black Market** → in the beta, its reagent vendor sold Black Lotus and Arcane Crystal for a flat 50 gold."),
    dm("**Save 150 gold for a Gift of Galloping at 60** → the beta Black Market sold it: +10% mounted speed for 15 days, stacking with other bonuses."),
]
TIPS["legacy"] += [
    "**Spend Legacy Points per character** → points are shared across your account, but each character picks its own perks.",
    "**Aim for 15 points first** → that unlocks the first cosmetic reward, a Replica Ironforge Air Rifle toy.",
    "**Push to 55 points for the Spectral Bear mount** → the track also gives a cub pet at 25 and a tabard at 40.",
    "**Clear Onyxia, all 13 Hyjal Summit bosses and all 8 Barrow Deeps bosses** → each is a Legacy Point.",
    "**Pick up PvP points even as a casual** → Ranks 3 and 7 and Field of Honor weeks 4, 7 and 10 are all Legacy challenges.",
    "**Get Exalted with the battleground reputations** → each of the four is a Legacy Point.",
    "**Finish the Lord Valthalak dungeon set questline** → it's one of only two Adventure challenges.",
    "**Level crafting professions, not gathering ones, for points** → only the six crafting professions have Legacy challenges.",
    dm("**Take Permanence if you camp a lot** → in the beta it made camp buffs last longer."),
]

DID_YOU_KNOW += [
    # leveling and combat (Blizzard Deep Dive recap; XP changes per Blizzard beta notes)
    ("vet", "Reaching 60 takes 4,084,700 XP, the same total as Classic."),
    ("vet", "Green monsters give less XP in Forever than in Classic. Blizzard says it balances the new food and camp buffs."),
    ("vet", "Blizzard aims for an ordinary monster to take a solo player about 10 to 15 seconds to kill."),
    ("vet", "Spell, melee and ranged hit are one stat in Forever, and so is crit."),
    ("vet", "Divine Spirit, Blessing of Kings and Improved Mark of the Wild are baseline in Forever. No talent points needed."),
    ("vet", "Talent trees add a 16-point milestone talent between the classic 11, 21 and 31."),
    ("new", "Every race in Forever has two active and two passive racial abilities."),
    ("vet", "Six race and class combos are new: Gnome Priest, Human Hunter, Dwarf Shaman, Orc Mage, Troll Warlock and Undead Paladin."),
    ("new", "Undead Paladins and Dwarf Shamans are playable. In 2004, those classes belonged only to the other faction."),
    ("vet", "Paladins get Holy Strike at level 6 and baseline Consecration at 20, and Judgement no longer eats your Seal."),
    ("vet", "Paladins still have no interrupt and no slow in Forever. Blizzard kept that weakness on purpose."),
    ("vet", "The Mor'ladim quest in Duskwood now also offers the Ladimore Heirloom Ring for spellcasters."),
    ("vet", "Hemet Nesingwary's Stranglethorn quests add a Master Hunter's Spellsword option for casters."),
    ("vet", "Uncommon and rare dungeon drops unlock their look for every eligible player in the group, not just the winner."),
    ("new", "You can collect high-level appearances early, but you can't wear them as transmog until level 60."),
    ("new", "Choose Classic Mode on first launch and transmog turns off automatically. You still collect appearances."),
    ("vet", "Hardcore opens Feb 4, 2027 at 3 PM Pacific / 5 PM Central, with battlegrounds off. A character who dies there can transfer to another ruleset, even PvP, but never back."),
    ("vet", "The PvP ruleset uses faction balance systems similar to Season of Discovery."),
    ("vet", "Battlegrounds are shared across rulesets, except Hardcore."),
    # PvP (Blizzard, Oct 7)
    ("vet", "PvP Rank 1 takes 750 Rank Points. Rank 14 takes 24,750."),
    ("vet", "The rank track gives a tabard at Rank 1 and another at Rank 6, plus a battle standard at Rank 7."),
    ("vet", "Darkspear Islands is for levels 30–60, and the first team to 2,000 points wins."),
    ("vet", "Each side of Darkspear Islands has its own reputation: the Darkspear Raiders and the Theramore Expeditionary Force."),
    ("vet", "You can enter Darkspear Islands through a portal at your faction's base: the Merchant Coast for the Horde, Northwatch for the Alliance."),
    # raids and roadmap
    ("vet", "Onyxia's Lair came back as a 40-player raid on Dec 9. Every raider has to carry the Drakefire Amulet to get in, but you don't have to equip it."),
    ("vet", "Barrow Deeps has three entrances: Mount Hyjal, Winterspring and Blackmaw Hold."),
    ("new", "Forever's level cap is a permanent 60. New updates add zones, dungeons and raids instead of levels."),
    ("vet", "Forever's Hyjal is set after Archimonde's defeat, unlike the Burning Crusade raid that replays the battle."),
    ("vet", "Spring 2027 brings two new raids (10 and 20 players), two new dungeons, a new zone and a legendary questline."),
    ("vet", "Blizzard counts 8 bosses in Barrow Deeps, once Illidan's prison. Icy Veins and Warcraft Tavern list 9 encounters, from Chillhowl to Umbrinoth."),
    ("vet", dm("Hyjal Summit's 13 bosses include the Ancient of Decay, the Council of Thorns and the Wild King, per names in the client.")),
    ("vet", dm("Raid tier sets for all nine classes turned up in the game files in September, each with alternate colors.")),
    ("vet", dm("The beta client holds over eight hours of music, including a remastered main theme and a new Skyborne theme.")),
    ("vet", dm("About 20 zombie plague spells turned up in the game files on Oct 30. Blizzard hasn't announced an event.")),
    # camping and professions
    ("new", "Campfires can't hurt you below level 5. Blizzard changed that during the beta."),
    ("vet", "Cooks can upgrade campfires to hold 5 or 10 camp items."),
    ("vet", "Advanced Leatherworking recipes need a Tanning Rack, the Leatherworker's tier 2 camp item."),
    ("vet", "Profession titles come from the Azeroth Commerce Authority (Alliance) and Durotar Supply and Logistics (Horde)."),
    ("vet", "Gnome Engineers have a racial that makes their gadgets backfire less."),
    ("vet", "Mages have their own minor tradeskill, Comprehension, for reading scrolls that monsters drop."),
    ("vet", dm("Camp items come in three tiers per profession, at skill 20, 140 and 300.")),
    ("vet", dm("The Skinning camp item is a Camp Chair: +2% crit, standing in for Moonkin Aura.")),
    ("vet", dm("The Enchanting camp item is an Enchanted Lute, and its buff stands in for Mark of the Wild.")),
    ("vet", dm("First Aid's top camp item is a Plague Doctor's Laboratory.")),
    ("vet", dm("Engineers can make a Stealthman 52 that lets any class stealth out of combat on a cooldown.")),
    ("vet", dm("New crafting materials include Azerothium Bar, Legionite Bar and Torbernite.")),
    # zones and races
    ("vet", "Riverglades has the Bloodmaster's Ring, where you fight ogre brawlers."),
    ("new", "Shen'dralas is a new zone between Mulgore and Desolace, with dozens of new quests."),
    ("new", "Skyborne start on Zephras Isle in Skywall, one of the elemental planes."),
    ("vet", "Alliance Skyborne are the High Order. Horde Skyborne are the Windshapers."),
    ("vet", "Skyborne speak Darnassian."),
    ("vet", "Dalaran's dungeon has several paths, so each group picks its own route through the city."),
    ("vet", dm("On the beta map, Riverglades' faction hubs are Rog'mar (Horde) and Farholde Keep (Alliance), held by the Brotherhood of the Horse.")),
    # class and racial tuning (Blizzard beta notes, Oct 15, Oct 26 and Nov 2)
    ("vet", "Hunters must stand still for half a second before Auto Shot fires. Wands work the same way."),
    ("vet", "Battle Shout, Trueshot Aura and the Shaman buff totems all reach the whole raid in Forever."),
    ("vet", "Vampiric Embrace is on a 30-second cooldown and can't be resisted anymore."),
    ("vet", "Arcane Wrath, a new Arcane Mage talent, is a slow Arcane bolt that hits harder the more mana you have: it counts 5% of your maximum mana as extra spell damage."),
    ("vet", "Lava Burst was cut right before launch. Call of Thunder (+5% crit on Lightning Bolt and Chain Lightning) took its spot, and Elemental Mastery became Lightning Mastery."),
    ("vet", "Shaman totems now last 5 minutes, and weapon imbues last an hour."),
    ("vet", "Tranquil Air Totem is gone, and Fire Nova is now a spell that erupts from your fire totem."),
    ("vet", "Stoneform now cuts physical damage taken instead of adding armor."),
    ("vet", "Humans' Spirit racial doubled from 5% to 10% in the final racial pass."),
    ("vet", "Dwarves lost their crit racial in the final pass and got +1% hit instead."),
    ("horde", "Will of the Forsaken breaks Charm, Fear and Sleep, but it no longer leaves you immune afterward."),
    ("horde", "Cannibalize restores mana as well as health in Forever."),
    ("horde", "Undead Touch of the Grave now has a 15-second internal cooldown, down from 25, since Dec 1 it can't trigger on targets in breakable crowd control or roots, like Frost Nova, and since Dec 8 it hits for 4% of your maximum health instead of 5%."),
    ("horde", "Troll Berserking now lasts 15 seconds, up from 10."),
    ("horde", "Orc Command is back: +5% pet damage for Hunters and Warlocks. Blood Fury is on a 2-minute cooldown."),
    ("horde", "Tauren Plainsrunning lost its mounted speed in the final pass, but now builds to +60% on foot."),
    ("vet", "Ice Lance has an 8-second cooldown shared with Fire Blast, and Frost Blast is gone."),
    ("vet", "Paladins learn Righteous Fury at level 10, down from 16."),
    # economy
    ("new", "Gold is tight early. In the beta, three PC Gamer writers earned about 2.5 gold together in their first two hours."),
    ("vet", dm("The beta Black Market sold a Gift of Galloping: +10% mounted speed for 15 days, for 150 gold.")),
    ("vet", dm("The beta client lets you bank up to 25,000 Honor, up from 15,000 earlier in the beta.")),
]

# Corrections from this pass
def _fix(pool, old, new):
    """Correct a line in place, keeping its datamined marker."""
    pool[:] = [(dm(t.replace(old, new), t.source) if isinstance(t, DM) else t.replace(old, new)) for t in pool]


_fix(TIPS["pvp"], "at Merchant Coast in Dustwallow Marsh", "at the Merchant Coast in the Barrens")  # Blizzard: Merchant Coast is in the Barrens
_fix(TIPS["camping"], "burns for about 10 minutes", "burns for about 10 to 15 minutes")  # Blizzard said ~10; the beta client ran 15


# ------------------------------------------------------------------ 1.12.4: facts pass, Nov 9
# Checked against Blizzard's posts: WoW: Forever Hotfixes Nov 5 and Nov 6 (us.forums.blizzard.com/en/wow/t/2403040),
# "Dungeon Enemy XP Increased - November 8" (Kaivax), "Class Tuning Incoming - November 10" (Kaivax, no numbers yet).
# Faction lock on launch night: egamers.io, games.gg and Blizzard forum threads. Taldramir: Blizzard's launch stream,
# reported by Warcraft Tavern, Icy Veins and MeinMMO; its healer focus and questline are datamined (Wowhead).
# Dual spec at 40: Blizzard's class deep dives (Oct 7), reported by Kami Labs and Buyboost. Every line here is in
# facts_ledger.json with its source; the rolling check re-verifies the oldest entries each day.
TIPS["leveling"] += [
    "**Mix dungeon runs into your questing** → kill XP in dungeons went up 50% on Nov 8, and the dungeon quests still pay the biggest chunk of a run's XP.",
    "**Plan your level-40 gold for two things** → your first mount and dual specialization both unlock at 40.",
]
TIPS["professions"] += [
    "**Leatherworkers: build your Tanning Rack at 125** → a Nov 6 hotfix lowered it from 140, and its skill-up range moved down to match.",
]
TIPS["pvp"] += [
    "**Tauren: don't stack Plainsrunning before the gates open** → a Nov 5 hotfix stopped it stacking in the prep phase, and picking up a flag cancels it.",
]
DID_YOU_KNOW += [
    ("vet", "Forever's first new legendary is Taldramir, the Whispering Wood, a two-handed staff revealed an hour before launch."),
    ("vet", dm("Taldramir's questline in the client has three stages and ties into Hyjal Summit, and it looks built for healers.", "Wowhead")),
    ("new", "Dual specialization unlocks at level 40, the same level as your first mount."),
    ("vet", "Four days after launch, Blizzard raised kill XP in dungeons by 50% so repeat runs feel worth it."),
]


# ------------------------------------------------------------------ 1.12.5: facts pass, Nov 10
# Blizzard: WoW: Forever Hotfixes Nov 9 (us.forums.blizzard.com/en/wow/t/2403040, post #5; Blizzard news 24315281),
# "PvP Faction Balance Updates - November 10" (us.forums.blizzard.com/en/wow/t/2408781),
# "Class Tuning Incoming - November 10" (Enhancement advice).
TIPS["pvp"] += [
    "**Carrying a Nifty Stopwatch? Chain it with Sprint, Dash or Blink** → a Nov 9 hotfix stopped it sharing a cooldown with movement abilities.",
]
DID_YOU_KNOW += [
    ("vet", "On Nov 9 Blizzard lowered the player cap in crowded zones to ease congestion, and cut it further on the PvP ruleset."),
    ("vet", "Blizzard's PvP rulesets sat near a 55/45 faction split in the most lopsided region after launch week; the goal is as close to 50/50 as possible."),
]

# ------------------------------------------------------------------ 1.12.6: facts pass, Nov 11
# Blizzard: WoW: Forever Hotfixes Nov 10 (news.blizzard.com 24315281; us.forums.blizzard.com/en/wow/t/2403040, post #6).
TIPS["gold"] += [
    "**Turn in your quests as you go from level 48** → since Nov 10 most of them pay gold too, and Forever has no XP-to-gold conversion at 60, so saving them gets you nothing.",
]
TIPS["professions"] += [
    "**Blacksmiths: keep making Coarse Grinding Stones up to 90** → a Nov 10 hotfix raised their skill-ups from 75 to 90.",
]

# ------------------------------------------------------------------ 1.12.7: facts pass, Nov 12
# Blizzard: WoW: Forever Hotfixes Nov 11 (us.forums.blizzard.com/en/wow/t/2403040, posts #7 and #8).
TIPS["professions"] += [
    "**Tailors: stock one extra bolt per bag before you craft** → since Nov 11 the Woolen bags, Green Silk Pack and Red Mageweave Bag take 5 bolts and the Black Silk Pack 6, so you won't come up short mid-batch.",
]
DID_YOU_KNOW += [
    ("vet", "Paladin Judgements are ranged attacks (ranged hit, no melee procs), but since Nov 13 Judgement of Command is melee and triggers on-hit effects."),
    ("vet", "A Nov 11 hotfix cut the Twilight Forgemaster's Mark of Flames in Riverglades from +1,000 damage to +50 and toned down the Twilight Enforcer's Smash."),
]

# ------------------------------------------------------------------ 1.12.8: facts pass, Nov 13
# Blizzard: WoW: Forever Hotfixes (us.forums.blizzard.com/en/wow/t/2403040, post #9, Kaivax, Nov 12):
# the Nov 10 Enhancement changes were delayed and went live Nov 12, 10:45 a.m. PST.
DID_YOU_KNOW += [
    ("vet", "Since Nov 12, Enhancement's Mental Dexterity turns 33/66/100% of your Intellect into Attack Power, down from 50/100/150%."),
]

# ------------------------------------------------------------------ 1.12.9: facts pass, Nov 14
# Blizzard: WoW: Forever Hotfixes - November 13, 2026 (us.forums.blizzard.com/en/wow/t/2403040, post #10, Kaivax,
# Nov 14 01:54 UTC); full list also at wow.gg/guides/wow-forever-hotfixes-13-11-26.
TIPS["leveling"] += [
    "**Keep your dungeon group within 12 levels of the mobs** → since Nov 14, if anyone in the party is more than 12 levels above a mob, nobody gets kill XP for it.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 13, stuns between players and creatures have diminishing returns in both directions; before the fix they had none."),
    ("vet", "Since Nov 13, Windfury Totem can proc from melee abilities that don't use your main-hand weapon. The off-hand strikes of Whirlwind and Mutilate still can't trigger it."),
    ("vet", "Since Nov 13, the Warrior's Berserker Rage removes Sap, not just fear."),
]

# ------------------------------------------------------------------ 1.12.10: facts pass, Nov 16
# Blizzard: "Player-Level Dungeon XP Adjustment - November 14" (Kaivax, us.forums.blizzard.com/en/wow/t/2416343):
# the Nov 13 zero-XP rule now applies only when a party member is more than 12 levels above the mob.
# Also from WoW: Forever Hotfixes - November 13 (worldofwarcraft.blizzard.com/en-us/news/24315281).
TIPS["leveling"] += [
    "**Don't rush the Drowned City** → since Nov 13 its trash respawns every 2 hours instead of every hour, so a slow clear won't get re-pulled from behind.",
]
TIPS["basics"] += [
    "**Set up your second spec's action bars once** → since Nov 13 they no longer reset when you log out.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 13, Restoration's Wild Growth heals twice as much: its healing coefficient went from 3.3% to 6.6%."),
]

# ------------------------------------------------------------------ 1.12.11: facts pass, Nov 17
# Blizzard: WoW: Forever Hotfixes - November 16, 2026 (us.forums.blizzard.com/en/wow/t/2403040, post #11, Kaivax,
# Nov 17 02:17 UTC; also news.blizzard.com/en-us/article/24315281).
TIPS["camping"] += [
    "**Going fishing with friends? Put down a Fishing Rack** → since Nov 16 it gives lures to everyone, and the Bloated Fish it brings up drop more often.",
]
DID_YOU_KNOW += [
    ("vet", "From the Nov 17 maintenance, Vampiric Embrace heals the party for 10% of the Priest's Shadow damage, not 20%. The Priest gets double, so solo play is unchanged."),
    ("vet", "Since Nov 16, the reputation Formula: Enchant Boots - Speed is bind-on-pickup, as Blizzard intended, so new copies can't be traded."),
]

# ------------------------------------------------------------------ 1.12.12: facts pass, Nov 18 (Wednesday deep pass)
# Blizzard: WoW: Forever Hotfixes - November 17, 2026 (us.forums.blizzard.com/en/wow/t/2403040, post #12, Kaivax,
# Nov 18 03:24 UTC; also news.blizzard.com/en-us/article/24315281), and "Actions For Blackmaw Hold Abuse - 17 November"
# (Kaivax, eu.forums.blizzard.com/en/wow/t/643759; us.forums.blizzard.com/en/wow/t/2419757).
TIPS["leveling"] += [
    "**Bring a full group to Upper Blackrock Spire** → since Nov 17 its enemies are back to their intended health and damage, and Blizzard says it needs a full, careful group again.",
]
TIPS["camping"] += [
    "**Get off your mount and watch for the Resting aura on a Cozy Sleeping Bag** → since Nov 17 the aura shows you're inside the bag's area, and mounted players can't sleep on it.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 17, Soulforge Armor, the upgraded tank dungeon set, has Spell Power instead of Strength. Blizzard says Paladin tanks are leaning on Spell Power for their damage."),
    ("vet", "A pack of non-elite mobs in Blackmaw Hold dropped full elite dungeon loot until a Nov 16 hotfix. On Nov 17 Blizzard began removing the gold made by vendoring it and suspending the heaviest farmers; players who just ran the dungeon did nothing wrong."),
    ("vet", "Since Nov 17, the Battle for Alterac Valley quests need level 58 to accept, and you can no longer mount up in the Warsong Gulch starting rooms."),
]

# ------------------------------------------------------------------ 1.12.14: facts pass, Nov 20
# Blizzard: WoW: Forever Hotfixes - November 19, 2026 (us.forums.blizzard.com/en/wow/t/2403040, post #13, Kaivax,
# Nov 20 04:00 UTC; also news.blizzard.com/en-us/article/24315281).
TIPS["camping"] += [
    "**Keep your Scarce Herb Seeds out of the Seed Hybridizer** → it's back on since Nov 19, but scarce seeds can't go in any more and combining seeds can now fail.",
]
TIPS["travel"] += [
    "**Horde Skyborne: hit Honored before buying riding from Genn Fairweather** → since Nov 19 the 10% Honored discount finally applies to Apprentice and Journeyman Riding there.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 19, Retribution's Two-Handed Weapon Specialization boosts all the Holy damage a Paladin deals while wielding a two-hander, as the talent intended."),
    ("vet", "Since Nov 19, Motes of Unstable Magic are soulbound, so they can no longer be traded or sold on the Auction House."),
]

# ------------------------------------------------------------------ 1.12.15: facts pass, Nov 21
# Blizzard: WoW: Forever Hotfixes - November 20, 2026 (us.forums.blizzard.com/en/wow/t/2403040, post #14, Kaivax,
# Nov 21 00:28 UTC; also news.blizzard.com/en-us/article/24315281). Read via patchbot.io and mmo-champion.com mirrors.
TIPS["leveling"] += [
    "**Farming a dungeon? Alternate between two** → since Nov 20 each dungeon can only be reset and entered 5 times an hour (it was 10).",
]
TIPS["professions"] += [
    "**Smelt and smith at Toron Rockhoof's forge in Summit of Eternity** → since Nov 20 his forge and anvil finally work for Blacksmithing and smelting.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 20, the Stormshroud Armor 3-piece bonus has a 3% chance on a melee hit to restore 18 energy. It was 4% for 30."),
    ("vet", "Since Nov 20, a Combat Rogue's Blade Flurry correctly makes Shank hit an extra target."),
]

# ------------------------------------------------------------------ 1.12.16: facts pass, Nov 23
# No new Blizzard hotfix post since #14 (Nov 20). Unannounced Nov 22 hotfix: Wowhead (forever/news/...-383956) and
# foreverchanges.pro/patch-notes (first seen Nov 22 18:03 UTC) both report lockbox contents now go straight to bags.
DID_YOU_KNOW += [
    ("vet", "Since Nov 22, opening a lockbox, junkbox or sack of gems puts everything straight into your bags, so you can no longer peek inside first."),
]

# ------------------------------------------------------------------ 1.12.17: facts pass, Nov 24
# Blizzard: WoW: Forever Hotfixes - November 23, 2026 (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040, post #15, Kaivax), matched by Wowhead (forever/news/...-383972).
TIPS["professions"] += [
    "**Cooking for Well Fed? Clam dishes count again** → since Nov 23 Boiled Clams, Clam Chowder, Clam Linguine and the other clam recipes give their proper Well Fed buff.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 23, world buffs no longer fall off when you change zones, but they still drop the moment you enter a raid instance."),
    ("vet", "Until Nov 23, Fengus' Ferocity and the Darkmoon Faire buffs gave twice the power Blizzard intended. Both are back to normal now."),
    ("vet", "Since Nov 23, the Feralheart 4-piece bonus correctly grants 4 Energy every second for 5 seconds."),
]

# ------------------------------------------------------------------ 1.12.18: facts pass, Nov 26
# Blizzard: WoW: Forever Hotfixes - November 25, 2026 (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040), matched by bluetracker.gg (eu 639885) and wow.gg (wow-forever-hotfixes-25-11-26).
TIPS["pvp"] += [
    "**In Alterac Valley, take towers, graveyards and mines before you rush the general** → since Nov 25 objectives give more reputation and a bit more Honor, while killing the general gives much less of both.",
]
TIPS["travel"] += [
    "**Already ran Dreadsteed of Xoroth, or Justice and Retribution as a Forsaken Paladin? Talk to Zevrost in the Cleft of Shadow or Danitha Morr in Bandarion Keep** → since Nov 25 those epic mount quests come with Journeyman Riding, so you skip the 1,000g training.",
]
DID_YOU_KNOW += [
    ("vet", "Since Nov 25, Alterac Valley's generals, Warmasters and Marshals start with 4 stacks of a 20-minute buff and lose one each time an objective falls, and the long-match reputation bonus kicks in after 20 minutes instead of 60."),
    ("vet", "Since Nov 25, Balance Druids have Dreamstate instead of Moonfury, Moonkin Form adds 10% Arcane and Nature damage, and Improved Starfire is a 2-point talent; Druids who had 3 or more points in it got their talents reset."),
    ("vet", "Since Nov 25, Rogue poisons and Blinding Powder are temporarily bind-on-pickup, so for now you can't trade them or sell them on the Auction House."),
]

# ------------------------------------------------------------------ 1.12.21: facts pass, Dec 2 (deep)
# Blizzard: WoW: Forever Hotfixes - December 1, 2026 (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040), matched by patchbot.io (articles/2455-hotfixes-december-1-2026).
TIPS["leveling"] += [
    "**Keep food, bandages and potions stocked while you quest** → since Dec 1 outdoor enemies hit 20% harder, but all three now restore 25% more health, and drinks 25% more mana.",
]
TIPS["pvp"] += [
    "**Purge or Dispel Magic Frigid Power off enemy Mages** → since Dec 1 it's a Magic effect, so you can strip it.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 1, each point of Stamina above the first 20 gives 15 health instead of 10. Blizzard puts that at about 25% more health while leveling and about 35% at 60 in dungeon or Honor gear."),
    ("vet", "Since Dec 1, enemies in level 50+ dungeons deal 10% more damage. Lower-level dungeons weren't adjusted."),
]

# ------------------------------------------------------------------ 1.12.22: facts pass, Dec 4
# Blizzard: WoW: Forever Hotfixes - December 3, 2026 (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040/18, Kaivax, Dec 4 00:06 UTC).
TIPS["pvp"] += [
    "**Engineers: keep a Discombobulator Ray on your bars for world PvP** → since Dec 3 it dismounts its target, so a rider trying to run past you gets pulled off the mount.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 3, Dire Maul Tribute buffs fall off when you die. Before that fix they were surviving death."),
    ("vet", "Since Dec 3, Preparation resets Shank's cooldowns, and Relentless Strikes only gives what your talent points pay for; before, it acted as if every Rogue had all 5 points."),
    ("vet", "Since Dec 3, Tastyfish schools at the Stranglethorn Fishing Extravaganza keep spawning until the event ends, even after all the winners are declared."),
]

# ------------------------------------------------------------------ 1.12.23: facts pass, Dec 5
# Blizzard: WoW: Forever Hotfixes - December 4, 2026 (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040/19, Kaivax, Dec 5 02:13 UTC).
TIPS["pvp"] += [
    "**Hunters: stop weaving Strider Kick between Aimed Shot and Multi-Shot** → since Dec 4 all three share one cooldown, and the tooltips don't show it yet.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 4, Hunters hit softer across every spec: Arcane Shot does about 30% less damage, Hunter's Mark gives 90 Ranged Attack Power instead of 143, Trueshot Aura 90 instead of 100, Lone Wolf 15% instead of 20%, Volley has a 30-second cooldown and Summon Hawk does less (partly restored Dec 8)."),
    ("vet", "Since Dec 4, Elder Bloodmane's Purge in Blackmaw Hold can no longer strip your buffs."),
]

# ------------------------------------------------------------------ 1.12.24: facts pass, Dec 6
# Blizzard: "World of Warcraft: Forever Raids Go Live December 9" (news.blizzard.com/en-us/article/24320506, Dec 3):
# unlock Dec 9 at 3:00 pm PST globally; Americas reset Tuesdays 7:00 am PST. Short first lockout also in
# halfbakedwarcraft.com and timesaver.gg.
DID_YOU_KNOW += [
    ("vet", "Onyxia is on a weekly lockout in Forever, resetting with the other raids instead of every five days."),
]

# ------------------------------------------------------------------ 1.12.25: facts pass, Dec 7
# Blizzard (Kaivax): "Class Tuning Incoming – December 4 & 7" (us.forums.blizzard.com/en/wow/t/2438971): Hunter
# changes Dec 4, the rest "on Monday, December 7". Transcribed by warcrafttavern.com and mmo-champion.com
# (content/14757). Confirmed live by "WoW: Forever Hotfixes - December 7, 2026" (us.forums.blizzard.com/en/wow/t/2403040/20,
# Kaivax, Dec 8 01:19 UTC), which also lists Garrote +18%, so Garrote is now in the Rogue line.
DID_YOU_KNOW += [
    ("vet", "In Blizzard's Dec 7 tuning, Rogues get a damage pass: Eviscerate +11%, Deadly Poison +35%, Instant Poison +20%, Rupture and Garrote +18%, Mutilate up to 100% weapon damage with a 50% bonus on poisoned targets, and Hemorrhage up to 145% weapon damage (210% with a dagger)."),
    ("vet", "In Blizzard's Dec 7 tuning, Righteous Fury's threat bonus goes from 33% to 80% and Seal of Fury turns all of its damage into an absorb instead of half, while Seal of Fury, Judgement of Fury and Holy Shield deal about 18% less damage."),
    ("vet", "In Blizzard's Dec 7 tuning, bear Druids get sturdier but less threatening: Natural Reaction gives up to 10% dodge, Thick Hide more armor and Lacerate twice the weapon damage per stack, while Maul, Lacerate and Primal Bite generate less threat."),
]


# ------------------------------------------------------------------ 1.12.26: facts pass, Dec 8
# Blizzard: "WoW: Forever Hotfixes - December 7, 2026" (us.forums.blizzard.com/en/wow/t/2403040/20, Kaivax,
# Dec 8 01:19 UTC; also news.blizzard.com/en-us/article/24315281 and Wowhead's Forever blue tracker).
TIPS["leveling"] += [
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 7, bind-on-pickup boss loot in dungeons, the Dire Maul Tribute chest included, only goes to players who were there when the boss died."),
    ("vet", "Since Dec 7, Potion of Demon Slaying and Potion of Beast Slaying also grant ranged attack power against demons and beasts."),
    ("vet", "Since Dec 7, Shadow Weaving gives 3% Shadow damage per stack instead of 2%, and Improved Mind Flay ramps each tick by 18/25% instead of 10/20%."),
    ("vet", "Since Dec 7, Lightning Mastery, Elemental's 31-point talent, is on a 2-minute cooldown instead of 3."),
]


# ------------------------------------------------------------------ 1.12.27: facts pass, Dec 9 (deep)
# Blizzard: "WoW: Forever Hotfixes - December 8, 2026" (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040; Wowhead's Forever blue tracker matches). Brooch line: shanethegamer.com
# (Dec 9), wowforever.vi.ki/raids and metammo.com/wow-forever/raids.
TIPS["travel"] += [
    "**Paladin or Warlock still missing Apprentice Riding after your level-40 class quest? Horde: see Zevrost in the Cleft of Shadow (Warlocks) or Danitha Morr in Bandarion Keep (Forsaken Paladins)** → since Dec 18 they teach it free. Alliance: Ursula Deline in the Slaughtered Lamb (Warlocks) or Lord Grayson Shadowbreaker in Stormwind Cathedral (Paladins).",
]
TIPS["professions"] += [
    "**Hold your Waylaid Crates for Dokimi and Marcy Baker's new quests** → since Dec 8 \"You're Hired!\" (3 more stocked crates) gives 3,000 reputation and \"Special Deliveries\" (3 Craftsman's Writs) 4,000, plus Merchant's Favor and a Sealed Writ each.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 8, Hunter and Warlock pets have 25% more base health and health scaling but 20% less auto-attack damage, Mend Pet and Health Funnel heal 25% more, and Hunter pets use your ranged hit chance."),
    ("vet", "Since Dec 8, Healthstones and healing items like the Recombobulators heal 25% more, and absorbs like the Arena Grand Master and Gnomish Harm Prevention Belt soak 25% more."),
    ("vet", "Since Dec 8, Craftsman's Writs are one-time quests instead of dailies, and pay more: Journeyman 175 reputation and up to 1 gold, Expert 225 and 2g 50s, Artisan 300 and 6 gold."),
]


# ------------------------------------------------------------------ 1.12.28: facts pass, Dec 10
# Blizzard: "WoW: Forever Hotfixes - December 9, 2026" (news.blizzard.com/en-us/article/24315281, Kaivax,
# Dec 9 13:48 PT; reposted by mmo-champion.com/content/14772 and classicwowforever.com's blue tracker).
TIPS["leveling"] += [
    "**Leveling an alt? Be in a capital when a world buff goes up** → since Dec 9 Warchief's Blessing and Might of Stormwind no longer reach Durotar, The Barrens, Elwynn, Westfall or Redridge, but they and Rallying Cry of the Dragonslayer now cover all six capitals.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 9, Enchant Bracer - Lesser Deflection and Enchant Necklace - Deflection give the +5 Defense their tooltips promise instead of +2."),
    ("vet", "Since Dec 9, Grand Crusader Dathrohan in Stratholme always transforms at 40% health, and Premium Grimm Tobacco reliably spawns Ezra Grimm."),
    ("vet", "Darkmoon Faire Decks work in Forever as of Blizzard's Dec 9 hotfixes."),
]


# ------------------------------------------------------------------ 1.12.29: facts pass, Dec 11
# Blizzard: "WoW: Forever Hotfixes - December 10, 2026" (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040) and Kaivax's "WoW Forever Raid Adjustments – December 10"
# (us.forums.blizzard.com/en/wow/t/2446356; copied by classicwowforever.com's blue tracker).
DEEP_DIVES["raids"][1].extend([
    "**Softer since Dec 10:** every enemy in Barrow Deeps and Hyjal Summit does 25% less melee damage, and many early and mid bosses lost 10–20% of their health. Blizzard wants groups who clear Upper Blackrock Spire, Stratholme, Scholomance and Shaper's Terrace to make real progress on a first visit.",
    "**The Wild King Must Die** has given a reward since Dec 15. Already turned it in? Collect it from Rix Xizzix, the Lost and Found vendor in Booty Bay.",
])
TIPS["pvp"] += [
    "**Grab the flag in Warsong Gulch** → since Dec 10 each capture is worth 180 honor instead of 80.",
    "**Hunter in a premade? Lay traps on the flag carrier alongside the other Hunters** → since Dec 10 each Hunter's Explosive Trap and Frost Trap can sit on the same target at once, Explosive Trap hits reliably, and it triggers Entrapment.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 10, Rend Blackhand, Pyroguard Emberseer and Lord Valthalak in Blackrock Spire count as Elite, and the Chromatic Elite Guards respawn with General Drakkisath."),
]


# ------------------------------------------------------------------ 1.12.30: facts pass, Dec 12
# Blizzard: "WoW: Forever Hotfixes - December 11, 2026" (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040; seramate.com's blue tracker copy matches).
TIPS["leveling"] += [
    "**Leveling a Priest, Mage or Warlock? Lean on your low-rank shields and Drain Life** → since Dec 11 Power Word: Shield ranks 1–6 absorb 30% more, Mana Shield ranks 1–4 and Ice Barrier ranks 1–2 20% more, and Drain Life ranks 1–4 drains 20% more. Max ranks are unchanged.",
]
TIPS["professions"] += [
    "**Alchemists: redo your Flask of the Titans math** → since Dec 11 it takes 20 Gromsblood (was 30) and 6 Stonescale Oil (was 10), and every 30-minute stat elixir now lasts an hour, so raiders use half as many.",
]
DEEP_DIVES["raids"][1].extend([
    "**Anara Chillwind (Hyjal Summit):** Singularity and Starfall can be resisted since Dec 11. After the Dec 15–16 cuts Lunar Mark hits 3 targets, Lunar and Umbral Expulsion reach 10 yards instead of 20, and Singularity ticks every second instead of every half-second.",
])
DID_YOU_KNOW += [
    ("vet", "Since Dec 11, Damaged Undermine Supply Crates drop more materials, weighted toward raiding herbs, and can hold Dark Rune and Death Lotus. Raw Winter Squid, Stonescale Eel, Devilsaur Leather and Huge Emerald are out."),
]


# ------------------------------------------------------------------ 1.12.31: facts pass, Dec 13
# Blizzard (Kaivax): "WoW Forever Class Tuning Incoming - December 15" (us.forums.blizzard.com/en/wow/t/2447984,
# Dec 12 05:55 UTC). 1.12.34: live, confirmed by "WoW: Forever Hotfixes - December 15, 2026"
# (news.blizzard.com/en-us/article/24315281; Wowhead blue tracker and mmo-champion.com/content/14787 copies match).
DID_YOU_KNOW += [
    ("vet", "Since Dec 15, Holy Shock's base healing is doubled, Oath of Light's max-level bonus is 600 to Holy Shock (was 345) and 350 to Flash of Light (was 175) and costs no mana, Illumination refunds 70% (was 50%), and Infusion of Light has no charges: it cuts Holy Light's cast by 1 second for its full 15 seconds."),
    ("vet", "Since Dec 15, Soul Warding cuts Power Word: Shield's cost by 60% instead of 15%, Penance's base healing is doubled, and Power Infusion always buffs the Priest too and boosts Power Word: Shield."),
    ("vet", "Since Dec 15, Riptide has an 8-second cooldown (was 12) with an instant first tick, twice the spell power per tick and a 50% Chain Heal bonus (was 25%). Tidal Focus saves 2–10% mana (was 1–5%) and Mana Tide Totem gives 25% more."),
]
TIPS["pvp"] += [
    "**Arms Warrior? Open with Spearing Strike** → since Dec 15 it generates 15 Rage instead of costing 15, comes up every 15 seconds (was 20), and gets its bonus damage against targets wearing a physical absorb like Power Word: Shield or Ice Barrier. Mortal Strike now hits for 150% weapon damage (was 100%).",
]


# ------------------------------------------------------------------ 1.12.32: facts pass, Dec 14
# Blizzard (Kaivax): "WoW Forever Raid Items Update Incoming" (us.forums.blizzard.com/en/wow/t/2447823,
# Dec 12; bluetracker.gg and classicwowforever.com copies). 1.12.33: live since the Dec 14 hotfixes
# (news.blizzard.com/en-us/article/24315281: most raid gear "modestly improved"), so the line is no longer "planned".
DEEP_DIVES["raids"][1].extend([
    "**Raid loot update, Dec 14:** Blizzard improved most drops from Barrow Deeps, Hyjal Summit and Onyxia's Lair. Items from each raid's first-half bosses got more useful, and items from its later bosses also got modest item-level increases.",
])


# ------------------------------------------------------------------ 1.12.33: facts pass, Dec 15
# Blizzard: "WoW: Forever Hotfixes - December 14, 2026" (news.blizzard.com/en-us/article/24315281;
# us.forums.blizzard.com/en/wow/t/2403040; Wowhead blue tracker and wow.gg copies match).
DEEP_DIVES["raids"][1].extend([
    "**Hyjal Summit and Barrow Deeps, since Dec 14:** Underdusk Frenzies hit significantly softer in melee, and in Barrow Deeps' Well of Sorrow you can cast again while both Power Overwhelming and Clearcasting are up. Power Overwhelming no longer follows you out of the raid.",
])
DID_YOU_KNOW += [
    ("vet", "Since Dec 14, Frostbolt's chance to apply Winter's Chill scales with that Frostbolt's cast time against the maximum. Blizzard's examples: 40% on a 1-second Frostbolt with Improved Frostbolt, 50% on a 1.5-second one without it, so reaching five stacks takes about as long whatever rank you cast."),
]
TIPS["pvp"] += [
    "**Picking fights at the Summit of Eternity flight point in Hyjal? Pull them away first** → since Dec 14 Blizzard has extra guards near the flight master there to cut down on skirmishes.",
]

# ------------------------------------------------------------------ 1.12.34: facts pass, Dec 16 (deep)
# Blizzard: "WoW: Forever Hotfixes - December 15, 2026" (news.blizzard.com/en-us/article/24315281; Wowhead blue tracker,
# mmo-champion.com/content/14787 and icy-veins.com copies match); Kaivax's "WoW: Forever Additional Raid Adjustments -
# December 16" (us.forums.blizzard.com/en/wow/t/2452302, Dec 16 02:13 UTC); Kaivax on PvP items
# (us.forums.blizzard.com/en/wow/t/2450860/2, Dec 15 03:21 UTC; same text eu.forums.blizzard.com/en/wow/t/650468/66).
DEEP_DIVES["raids"][1].extend([
    "**Softer again, Dec 15–16:** non-boss enemies in Barrow Deeps and Hyjal Summit lost 15% health twice, plus 10% melee damage, and almost every boss got cut: the Wild King, Ravus and Darlissa and the Time-Lost Battalion -40% health, Onyxia -33%, and Well of Sorrow's enrage timer is 60 seconds longer. Umbrinoth is left alone on purpose as an optional challenge.",
])
TIPS["pvp"] += [
    "**Hold off on judging your epic PvP gear** → Blizzard plans to raise epic PvP armor to item level 68 (chests and legs to 70) and Rank 14 weapons to 68 with more Stamina. Its hotfix posts through Dec 18 don't list the change yet.",
]
DID_YOU_KNOW += [
    ("vet", "Since Dec 15, Fury Warriors Enrage for 12 seconds: a 30% chance for 2–10% more physical damage when hit, and a sure 5–25% when crit. A crit Enrage is only overwritten by the weaker one in its last 3 seconds."),
]

# ------------------------------------------------------------------ 1.12.35: facts pass, Dec 17
# Blizzard: "WoW: Forever Hotfixes - December 16, 2026" (us.forums.blizzard.com/en/wow/t/2403040/27, Kaivax;
# Wowhead blue tracker and bluetracker.gg copies of news.blizzard.com/en-us/article/24315281 match).
DEEP_DIVES["raids"][1].extend([
    "**Council of Thorns (Hyjal Summit), since Dec 16:** Lady Starsong's Astral Influence, Starsurge and Arcane Wrath can no longer be dodged by breaking line of sight, Dire Cat Form deals half the damage, and Hurricane and Rake tick every 3 seconds.",
])
TIPS["leveling"] += [
    "**Tirion missing for \"In Dreams\" in Western Plaguelands? Hand it in to him in Eastern Plaguelands** → since Dec 16 either Tirion takes the turn-in, so you're not stuck waiting on him in the west.",
]

# ------------------------------------------------------------------ 1.12.36: facts pass, Dec 18
# Blizzard: "WoW: Forever Hotfixes - December 17, 2026" (news.blizzard.com/en-us/article/24315281; mmo-champion.com/content/14797
# matches) and "Hardcore Ruleset Goes Live February 4" (news.blizzard.com/en-us/article/24319210; Wowhead copy matches).
TIPS["gold"] += [
    "**Put an herb run back in your routine** → since Dec 17 the average node gives twice the herbs (scarce and zone- or quest-specific ones excluded), and high-level herbs like Dreamfoil, Plaguebloom and Icecap have a 1–3% chance to include a bonus Black Lotus.",
    "**Got a spare Formula: Enchant Bracer - Agility? Pass it on** → since Dec 17 it's no longer bind-on-pickup, so it can go to your guild's enchanter or the Auction House.",
]
TIPS["travel"] += [
    "**Want the Venomhide Ravasaur? Skip the Raptor Riding** → since Dec 17 the mount doesn't require it, and its cast time is 3 seconds like other mounts.",
]
DEEP_DIVES["raids"][1].extend([
    "**Died in Barrow Deeps?** Since Dec 17, talk to the ghostly Fallen Warden near the Winterspring entrance while you're a ghost, to teleport your spirit to the Mount Hyjal entrance.",
])

# ------------------------------------------------------------------ 1.12.37: facts pass, Dec 19
# Blizzard: "WoW: Forever Hotfixes - December 18, 2026" (news.blizzard.com/en-us/article/24315281; Wowhead news 384307
# matches), "A Letter From the WoW Forever Team" (eu.forums.blizzard.com/en/wow/t/652370) and the Forever section of
# "The Festive Feast of Winter Veil Fun Has Begun!" (news.blizzard.com/en-us/article/24315750).
TIPS["camping"] += [
    "**Cancel a low-rank Blessing of Wisdom if your camp's Mana Well is stronger** → since Dec 18 any rank of the blessing sets Mana Well to 0 mp5, but the camp buff stays on you and resumes once the blessing is gone.",
]
TIPS["leveling"] += [
    "**Need Shadowshard Fragments in Maraudon or the Reliquary of Tyr in Blackmaw Hold? Go with friends on the same quest** → since Dec 18 the fragments drop for the whole group and several party members can loot the Reliquary, so one run covers everyone.",
    "**Level 30 or higher? Visit Kaymard Copperpinch (Horde) before Winter Veil ends Jan 2** → \"Stolen Winter Veil Treats\" leads to a Smokywood Pastures Special Gift, and from 40 \"Metzen the Reindeer\" and \"The Hero of the Day\" give Preserved Holly.",
]
DEEP_DIVES["raids"][1].extend([
    "**Sonya Darkhallow (Barrow Deeps), since Dec 18:** the Cache of the Wardens is no longer locked when it spawns and everyone in the fight can loot it, and you shouldn't get stuck in combat inside the Seat of the Raven any more.",
])
DID_YOU_KNOW += [
    ("vet", "Blizzard says the size and pace of the past month's changes won't be the norm going forward, and that it will talk about future content and systems in the new year (team letter, Dec 18)."),
    ("new", "Winter Veil runs through Jan 2 in Forever, with quests in Orgrimmar and Ironforge. On Dec 25, Greatfather Winter leaves presents under the tree."),
]

# ------------------------------------------------------------------ 1.12.38: facts pass, Dec 20
# Blizzard (Kaivax): "The WoW Forever Patch 1.60.2 Public Test Realm" (us.forums.blizzard.com/en/wow/t/2452142, Dec 15) and
# "PTR Patch 1.60.2 Development Notes" (eu.forums.blizzard.com/en/wow/t/651768, Dec 16). Sundered Armor is read from the
# PTR client by foreverdb.net and foreverchanges.pro; Blizzard hasn't posted notes for it.
TIPS["legacy"] += [
    "**Curious about Hardcore? Try it on the PTR before Feb 4** → switch WoW Forever's game version to PTR in the Battle.net app and pick the Hardcore ruleset, so your first deaths cost nothing. Blizzard calls it an early playtest that can go offline without notice.",
]
DID_YOU_KNOW += [
    ("vet", dm("On the 1.60.2 PTR, Sunder Armor and Expose Armor apply one shared debuff, Sundered Armor, and Expose Armor sets one stack per combo point, up to 5. It isn't on the live servers.")),
]

# ------------------------------------------------------------------ 1.12.39: facts pass, Dec 22
# Blizzard (Kaivax): "Mage Tuning Incoming - December 22" (us.forums.blizzard.com/en/wow/t/2457893, Dec 21 18:54 UTC;
# classicwowforever.com and mmo-champion.com/content/14804 match). To be confirmed in the hotfix notes once live.
TIPS["leveling"] += [
    "**Fire or Arcane Mage? Re-test your spell choices** → since the Dec 22 (US) and Dec 23 (EU) maintenance, base damage is up on Arcane Wrath by 19%, Arcane Blast by 14%, Arcane Missiles and Fireball's impact by 13%, Scorch by 12%, Pyroblast's impact by 11% and Fire Blast by 9%, with more Mage changes expected in January.",
]

# ------------------------------------------------------------------ 1.12.40: facts pass, Dec 23
# No WoW Token or boosts: Clay Stone in BlizzCon interviews (gamesradar.com and warcrafttavern.com, Sep 14), repeated
# on X Dec 21 per gamerfuzion.com (one source, so the line keeps to the BlizzCon statement).
DEEP_DIVES["gold"][1].insert(0,
    "**No shortcut:** Blizzard has said it has no plans for a WoW Token or level boosts in Forever (Clay Stone, BlizzCon interviews), so gold and levels come from playing.")

# ------------------------------------------------------------------ 1.12.41: facts pass, Dec 25
# Mage buffs live: timesaver.gg (Dec 22 US / Dec 23 EU) and maxdps.com/forever/patch-notes/2026-12-22; Blizzard's
# hotfix post hasn't listed them yet. Oils and Chili: read from the client (maxdps.com, foreverchanges.pro,
# wowforever.vi.ki); not in Blizzard's notes.
DID_YOU_KNOW += [
    ("vet", dm("Since the Dec 22 maintenance, Shadow Oil, Frost Oil and Dragonbreath Chili no longer gain damage from your spell power. Blizzard's notes don't list it.")),
]

# ------------------------------------------------------------------ 1.9: what's new
# Player-facing release notes: /whatsnew, the 🆕 line in the next post after a release, and the
# What's new page (foreversherpa.github.io/whatsnew.html). Newest first. "line" is the one-liner a
# server sees in its next post; None means the release isn't worth interrupting anyone for.
# "internal": True keeps a behind-the-scenes release out of /whatsnew and the What's new page.
WHATSNEW_URL = SITE_URL + "/whatsnew.html"
RELEASE_NOTES = [
    {"version": "1.12.42", "date": "2026-12-26", "title": "Warrior duel record",
     "line": None, "internal": False,
     "notes": ["Corrected: the Warrior PvP lines now give the real beta tournament number (4 of 15 duels won against other classes at level 30) instead of saying warriors struggled against kiting classes, which no source says."]},
    {"version": "1.12.41", "date": "2026-12-25", "title": "Mage buffs are live",
     "line": None, "internal": False,
     "notes": ["Updated: the Mage damage buffs tip now says they're live since the Dec 22 (US) and Dec 23 (EU) maintenance. New (datamined): Shadow Oil, Frost Oil and Dragonbreath Chili no longer scale with spell power since Dec 22."]},
    {"version": "1.12.40", "date": "2026-12-23", "title": "No WoW Token, and Mage tuning timing",
     "line": None, "internal": False,
     "notes": ["New: the gold deep dive notes Blizzard has no plans for a WoW Token or level boosts in Forever. The Mage damage buffs tip stays up through Dec 27, since Blizzard hasn't yet posted them as live and EU maintenance is Dec 23."]},
    {"version": "1.12.39", "date": "2026-12-22", "title": "Mage tuning and Arcane Wrath",
     "line": None, "internal": False,
     "notes": ["New: Blizzard's Mage damage buffs planned for this week's maintenance (Arcane Wrath +19%, Arcane Blast +14%, Fireball and Arcane Missiles +13%, Scorch +12%, Pyroblast +11%, Fire Blast +9%). Corrected: Arcane Wrath is a damage spell that scales with 5% of your max mana, not a passive spell power bonus."]},
    {"version": "1.12.38", "date": "2026-12-20", "title": "Barrow Deeps bosses and the Hardcore PTR",
     "line": None, "internal": False,
     "notes": ["Updated: the Barrow Deeps lines now name the bosses in the live raid instead of names from the game files, and the Onyxia line says you carry the Drakefire Amulet without equipping it. New: how to try Hardcore on the PTR before Feb 4, and a datamined Sunder Armor and Expose Armor change on the 1.60.2 PTR."]},
    {"version": "1.12.37", "date": "2026-12-19", "title": "Dec 18 hotfixes and Winter Veil",
     "line": None, "internal": False,
     "notes": ["New: camp buffs pause instead of vanishing when a similar class buff lands, shared quest loot in Maraudon and Blackmaw Hold, the Sonya Darkhallow loot fix in Barrow Deeps, Winter Veil dates and quests, and Blizzard's letter about slowing the pace of changes. Updated: four trainers now teach missing Apprentice Riding free to Paladins and Warlocks, and the class mount tip no longer says you pay for riding."]},
    {"version": "1.12.36", "date": "2026-12-18", "title": "Hardcore date and Dec 17 hotfixes",
     "line": None, "internal": False,
     "notes": ["Updated: Hardcore now has a date, Feb 4, 2027 at 3 PM Pacific / 5 PM Central, and the Legacy lines explain which Hardcore points carry over. The Wild King's health cut is 40% (Blizzard says the 60% it first posted was a typo). New from the Dec 17 hotfixes: double herbs per node with a chance at bonus Black Lotus, Enchant Bracer - Agility formula no longer bind-on-pickup, Venomhide Ravasaur without Raptor Riding, and the Fallen Warden's ghost teleport in Barrow Deeps."]},
    {"version": "1.12.35", "date": "2026-12-17", "title": "Dec 16 raid nerfs",
     "line": None, "internal": False,
     "notes": ["Updated: Blizzard's Dec 16 raid cuts are live, so the raid deep dive now has the numbers (non-boss enemies lost another 15% health and 10% melee damage; the Wild King, Ravus and Darlissa and the Time-Lost Battalion -40%, Onyxia -33%, a longer Well of Sorrow enrage timer) and the Anara Chillwind line shows Lunar Mark on 3 targets. New: Council of Thorns line-of-sight change, and the \"In Dreams\" turn-in fix in the Plaguelands."]},
    {"version": "1.12.34", "date": "2026-12-16", "title": "Dec 15 hotfixes and class tuning",
     "line": None, "internal": False,
     "notes": ["Updated: Blizzard's Dec 15 class tuning is live, so the Holy Paladin, Priest, Restoration Shaman and Arms lines now say \"since Dec 15\" (Spearing Strike's cooldown also drops to 15 seconds), and the Shaman card shows Riptide's 8-second cooldown. The Wild King Must Die now gives its reward (earlier finishers claim it from Rix Xizzix in Booty Bay). New: Fury's reworked Enrage, 15% less trash health in Barrow Deeps and Hyjal Summit with more raid cuts rolling out from Dec 16 (Umbrinoth excluded), and Blizzard's planned epic PvP gear and Rank 14 weapon upgrade. Dropped the expired short-raid-week and talent-refund lines."]},
    {"version": "1.12.33", "date": "2026-12-15", "title": "Dec 14 hotfixes",
     "line": None, "internal": False,
     "notes": ["Updated: the raid loot rework is live since Dec 14, covering Barrow Deeps, Hyjal Summit and Onyxia's Lair. New: Winter's Chill now scales with Frostbolt cast time, Underdusk Frenzies hit softer, the Well of Sorrow casting fix, and extra guards at the Summit of Eternity flight point."]},
    {"version": "1.12.32", "date": "2026-12-14", "title": "Raid loot update heads-up",
     "line": None, "internal": False,
     "notes": ["New: Blizzard's raid item update, planned with the Dec 14 hotfixes, makes most Barrow Deeps and Hyjal Summit drops more useful and bumps item level on each raid's later bosses, so hang on to raid drops for now."]},
    {"version": "1.12.31", "date": "2026-12-13", "title": "Dec 15 class tuning preview",
     "line": None, "internal": False,
     "notes": ["New: Blizzard's class tuning planned for the Dec 15 maintenance, for Holy Paladins (Holy Shock, Oath of Light, Illumination), Discipline Priests (Soul Warding, Penance, Power Infusion), Restoration Shamans (Riptide, Mana Tide) and Arms Warriors (Spearing Strike makes Rage, Mortal Strike 150%). These lines drop off after Dec 15 until the hotfix post confirms them."]},
    {"version": "1.12.30", "date": "2026-12-12", "title": "Dec 11 hotfixes",
     "line": None, "internal": False,
     "notes": ["New from Blizzard's Dec 11 hotfixes: stronger low-rank Power Word: Shield, Mana Shield, Ice Barrier and Drain Life for leveling, cheaper Flask of the Titans and hour-long stat elixirs, a softer Anara Chillwind in Hyjal Summit, and better Damaged Undermine Supply Crates."]},
    {"version": "1.12.29", "date": "2026-12-11", "title": "Dec 10 hotfixes",
     "line": None, "internal": False,
     "notes": ["New from Blizzard's Dec 10 hotfixes: Barrow Deeps and Hyjal Summit are softer (25% less enemy melee damage, lower boss health), The Wild King Must Die rewards are coming by hotfix, Warsong Gulch flag captures give 180 honor, Hunter trap fixes, and Blackrock Spire's Rend, Emberseer and Valthalak now count as Elite."]},
    {"version": "1.12.28", "date": "2026-12-10", "title": "Dec 9 hotfixes",
     "line": None, "internal": False,
     "notes": ["New from Blizzard's Dec 9 hotfixes: Warchief's Blessing, Might of Stormwind and Rallying Cry now reach all six capitals and no longer the starter zones, Deflection enchants give their full +5 Defense, Stratholme's Dathrohan and Ezra Grimm fixes, and working Darkmoon Faire Decks. Dropped the expired Channeler's Ring swap line."]},
    {"version": "1.12.27", "date": "2026-12-09", "title": "Dec 8 hotfixes and raid day",
     "line": None, "internal": False,
     "notes": ["New from Blizzard's Dec 8 hotfixes: tougher Hunter and Warlock pets, Healthstones and healing items +25%, bigger Craftsman's Writ rewards and two new crate quests, and the Apprentice Riding fix for Paladin and Warlock class mounts. Touch of the Grave now hits for 4% of max health. Raids rundown adds the Brooch of the Wardens gate on Barrow Deeps' last three bosses. Dropped the outdated Item Restoration warning: Blizzard switched it back on Nov 16."]},
    {"version": "1.12.26", "date": "2026-12-08", "title": "Dec 7 hotfixes",
     "line": None, "internal": False,
     "notes": ["Blizzard's Dec 7 hotfix post confirms the class tuning is live. New: refunded Priest and Hunter talent points, bind-on-pickup dungeon loot only for players at the kill, Demon and Beast Slaying potions giving ranged attack power, Shadow Weaving and Improved Mind Flay buffs, and a 2-minute Lightning Mastery. Rogue line adds Garrote +18%."]},
    {"version": "1.12.25", "date": "2026-12-07", "title": "Dec 7 class tuning",
     "line": None, "internal": False,
     "notes": ["New: Blizzard's Dec 7 pre-raid tuning for Rogues (Eviscerate, poisons, Rupture, Mutilate, Hemorrhage), Protection Paladins (Righteous Fury threat, Seal of Fury absorb), bear Druids (dodge, armor, Lacerate, lower threat) and Elemental Shamans (Call of Thunder halves Lightning Bolt and Chain Lightning mana cost)."]},
    {"version": "1.12.24", "date": "2026-12-06", "title": "Raid unlock time",
     "line": None, "internal": False,
     "notes": ["Raids unlock Dec 9 at 3 PM PST (5 PM CST, 23:00 UTC), now in the Dec 9 post, /dates, the FAQ and the raid deep dive. New: weekly raid reset times, Onyxia on the weekly reset, and the short first raid week in the Americas."]},
    {"version": "1.12.23", "date": "2026-12-05", "title": "Dec 4 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: the Dec 4 Hunter damage cuts (Arcane Shot, Hunter's Mark, Trueshot Aura, Lone Wolf, Volley, Summon Hawk), Strider Kick sharing a cooldown with Aimed Shot and Multi-Shot, and Elder Bloodmane's Purge no longer stripping buffs. Lone Wolf line updated to 15%."]},
    {"version": "1.12.22", "date": "2026-12-04", "title": "Dec 3 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: the Discombobulator Ray dismounts its target, Dire Maul Tribute buffs drop on death, Preparation resets Shank and Relentless Strikes follows your talent points, and Tastyfish schools keep spawning until the Fishing Extravaganza ends."]},
    {"version": "1.12.21", "date": "2026-12-02", "title": "Dec 1 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: Stamina gives 15 health per point, food, bandages and potions heal 25% more while outdoor enemies hit 20% harder, level 50+ dungeons hit 10% harder, and Frigid Power can be dispelled. Touch of the Grave line updated."]},
    {"version": "1.12.20", "date": "2026-11-28", "title": "Facts check: Earthbound line trimmed",
     "line": None, "internal": True,
     "notes": ["No new hotfixes since Nov 25. The Earthbound line no longer gives a talent level or root duration that only one site lists."]},
    {"version": "1.12.19", "date": "2026-11-27", "title": "Facts check: Warrior line sourced",
     "line": None, "internal": True,
     "notes": ["No new hotfixes since Nov 25. Confirmed the Warrior Thunder Clap and Rend line against Blizzard's deep dive."]},
    {"version": "1.12.18", "date": "2026-11-26", "title": "Nov 25 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: Alterac Valley rewards objectives over the general kill, Warlock and Paladin epic mount quests now grant Journeyman Riding (earlier finishers get it free), Balance Druid talent changes, and Rogue poisons are temporarily bind-on-pickup."]},
    {"version": "1.12.17", "date": "2026-11-24", "title": "Nov 23 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: world buffs now survive zone changes (not raid entry), clam dishes give Well Fed again, Fengus' Ferocity and Darkmoon Faire buffs are back to normal strength, and the Feralheart 4-piece works."]},
    {"version": "1.12.16", "date": "2026-11-23", "title": "Lockboxes open straight into your bags",
     "line": None, "internal": False,
     "notes": ["New: since Nov 22, lockboxes, junkboxes and sacks of gems put their contents straight into your bags, so you can't peek inside first."]},
    {"version": "1.12.15", "date": "2026-11-21", "title": "Nov 20 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: dungeons can be reset and entered 5 times an hour (was 10), Toron Rockhoof's forge in Summit of Eternity works, the Stormshroud Armor set bonus is weaker, and Blade Flurry now spreads Shank."]},
    {"version": "1.12.14", "date": "2026-11-20", "title": "Nov 19 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: the Seed Hybridizer is back (scarce seeds can't go in, and combining can fail), Horde Skyborne finally get the Honored riding discount from Genn Fairweather, Retribution's two-hander talent boosts all Holy damage, and Motes of Unstable Magic are soulbound."]},
    {"version": "1.12.13", "date": "2026-11-19", "title": "Facts check: Item Restoration still off",
     "line": None, "internal": True,
     "notes": ["Kept the Item Restoration tip a week longer: Blizzard hasn't switched it back on."]},
    {"version": "1.12.12", "date": "2026-11-18", "title": "Nov 17 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: Upper Blackrock Spire back to full difficulty, the Cozy Sleeping Bag's Resting aura, Soulforge Armor's Spell Power for Paladin tanks, Blizzard's Blackmaw Hold crackdown, and the level-58 Alterac Valley quests.",
               "Corrected: the Leatherworking Camp Tent adds rested XP worth 5% of a level (it isn't a buff that survives death), the Expert Campfire is placed at Cooking 220, Warrior crits give 100% more Rage, and Blizzard hasn't said Hyjal Summit drops the first legendary."]},
    {"version": "1.12.11", "date": "2026-11-17", "title": "Nov 16 hotfixes",
     "line": None, "internal": False,
     "notes": ["New: Fishing Racks give everyone lures, Vampiric Embrace's party healing halved from the Nov 17 maintenance (solo unchanged), and the reputation Enchant Boots - Speed formula is now bind-on-pickup."]},
    {"version": "1.12.10", "date": "2026-11-16", "title": "Dungeon XP rule loosened",
     "line": None, "internal": False,
     "notes": ["Dungeon kill XP: since Nov 14 it's only lost when someone in the group is more than 12 levels above the mob (Nov 13 it was any gray mob).",
               "New: the Drowned City's 2-hour trash respawn, second-spec action bars that stay put, and Wild Growth's doubled healing. The Blessed Band swap runs until raids open on Dec 9."]},
    {"version": "1.12.9", "date": "2026-11-14", "title": "Nov 13 hotfixes",
     "line": None, "internal": False,
     "notes": ["Paladin Judgement of Command now counts as melee and triggers on-hit effects; the other Judgements stay ranged.",
               "New: no dungeon kill XP if a mob is trivial for anyone in the group, stun diminishing returns with creatures, Windfury Totem procs, Berserker Rage removes Sap, and the Channeler's Ring swap."]},
    {"version": "1.12.8", "date": "2026-11-13", "title": "Enhancement changes went live Nov 12",
     "line": None, "internal": False,
     "notes": ["Blizzard's Nov 10 Enhancement Shaman changes were delayed and went live on Nov 12: the Windfury tip and the class tuning fact now say so.",
               "New: Maelstrom Weapon's per-rank proc rate and Mental Dexterity's lower Intellect-to-Attack Power ratio.",
               "The 1-copper Auction House deposit arrives with the weekly maintenance on Nov 17 (Nov 18 in Europe)."]},
    {"version": "1.12.7", "date": "2026-11-12", "title": "Nov 11 hotfixes",
     "line": None, "internal": False,
     "notes": ["The 1-copper Auction House deposit was pulled from the Nov 10 hotfixes; it now arrives with the Nov 17 maintenance.",
               "New from the Nov 11 hotfixes: Tailoring bag costs, Item Restoration switched off, Paladin Judgement as a ranged attack, and easier Twilight elites in Riverglades."]},
    {"version": "1.12.6", "date": "2026-11-11", "title": "Nov 10 hotfixes and class tuning",
     "line": None, "internal": False,
     "notes": ["Updated for Blizzard's Nov 10 hotfixes: Stormstrike's 8-second cooldown, Warlock demon health, Wrack and Soul Siphon, the Journeyman Campfire at Cooking 90.",
               "New tips: quest gold from level 48, Windfury Weapon with Windfury Totem, Affliction DoTs before Wrack, and Coarse Grinding Stones to 90.",
               "Paladin card: Twist of Light is gone; the 31-point Retribution talent is Unsealed Wrath."]},
    {"version": "1.12.5", "date": "2026-11-10", "title": "Faction balance and Nov 9 hotfixes",
     "line": None, "internal": False,
     "notes": ["Updated for Blizzard's Nov 10 faction balance post: new Horde characters on NA PvP are getting harder to make.",
               "New tips from the Nov 9 hotfixes: Nifty Stopwatch with Sprint, Dash or Blink, the Warlock Felsteed riding fix, and Enhancement's move to Strength gear."]},
    {"version": "1.12.4", "date": "2026-11-09", "title": "Fresh facts from the live game",
     "line": None, "internal": False,
     "notes": ["Hotfix and patch-note headlines lead the news section, marked 🔧.",
               "New facts and tips show first, one a day, before they join the regular rotation. Time-limited ones retire on their own.",
               "Updated for launch week: dungeon kill XP is up 50%, the PvP faction lock, the Tanning Rack at 125, Plainsrunning in battlegrounds, the Voidwalker's extra health, Taldramir and dual spec at 40."]},
    {"version": "1.12.3", "date": "2026-11-06", "title": "Cleaner logs, welcome fallback",
     "line": None, "internal": True,
     "notes": ["If Discord won't show the 📍 Post here button in a server, the welcome and setup reminder still arrive, pointing to `/setup`."]},
    {"version": "1.12.2", "date": "2026-11-03", "title": "Steadier buttons and schedules",
     "line": None, "internal": False,
     "notes": ["Roll call: if Discord is slow to answer a click, your class is still saved and the board catches up on the next click.",
               "Changing your post times with `/frequency` or `/setup` no longer sends a slot you just moved into the past. It waits for tomorrow, or use `/postnow`."]},
    {"version": "1.12.1", "date": "2026-11-03", "title": "Launch class tuning",
     "line": None, "internal": False,
     "notes": ["Class cards, `/keybinds` and rotations match Blizzard's Nov 2 launch notes.",
               "Shaman: Lava Burst is gone (Call of Thunder takes its spot), Elemental Mastery is now Lightning Mastery, Totemic Projection is now Totemic Call, Stormstrike is on a 6-second cooldown.",
               "Mage: Ice Lance does 300% more to frozen targets and shares an 8-second cooldown with Fire Blast.",
               "Hunter traps share one cooldown; Paladin Salvation is gone; Priest Holy Binding replaces Binding Heal and Shadow Word: Death costs 30% health on a miss.",
               "Warlock pets have less health, and Drain Soul's shards come from the kill."]},
    {"version": "1.12.0", "date": "2026-11-02", "title": "Launch night, raid day, and no end date",
     "line": "a post an hour before launch and one when servers go live (no pings), a raid rundown on Dec 9, and daily posts keep going after raids open.",
     "internal": False,
     "notes": ["Launch night: a heads-up an hour before, and a \"WoW: Forever is live\" post the moment servers open. No pings.",
               "Dec 9 gets its own raid rundown: Barrow Deeps, Hyjal Summit and Onyxia's Lair, plus the Drakefire Amulet attunement.",
               "No end date. After raids open, posts keep going as \"Day N of WoW: Forever\", with raids in the topic rotation.",
               "If the bot loses permission to post in your countdown channel, it says so once in your server's main channel instead of going quiet."]},
    {"version": "1.11.1", "date": "2026-10-31", "title": "Setup fixes",
     "line": None, "internal": False,
     "notes": ["`/setup` understands 24-hour times written with pm, like `16pm, 22pm`.",
               "`/postnow` posts today's full post if it never went out, or if you've moved the bot to a new channel since.",
               "`/frequency times:3` now means three posts a day."]},
    {"version": "1.11.0", "date": "2026-10-31", "title": "More tips, more facts",
     "line": "over 60 new tips, 70+ new facts, a 🎲 fun-fact button in `/draggedalong`, and `/datamined` for admins who'd rather skip datamined info (it's labeled ⛏️).",
     "internal": False,
     "notes": ["Every `/tips` topic now has at least 15 tips, researched against Blizzard's posts and the latest beta notes.",
               "Over 70 new did-you-know facts, so check-ins repeat far less often.",
               "Some tips and facts come from game files or beta testing. They're labeled *⛏️ datamined, may change*, and admins can hide them with `/datamined`.",
               "Plus One mode has its own new-player facts: tap 🎲 **A fun fact** in `/draggedalong`.",
               "Fixes: the Darkspear Islands Horde base is in the Barrens, Ice Lance's bonus against frozen targets is corrected, and Shaman talents match the Oct 15 changes. Onyxia's Lair is now listed with the Dec 9 raids."]},
    {"version": "1.10.8", "date": "2026-10-31", "title": "BiS in the glossary",
     "line": None, "internal": False,
     "notes": ["`/whatdoesthatmean bis` explains best in slot. Forever's BiS lists come once the servers are live."]},
    {"version": "1.10.7", "date": "2026-10-30", "title": "Time zone fix",
     "line": None, "internal": False,
     "notes": ["Typing a region like `America/` in `/setup` no longer breaks the time zone suggestions, and `American/Chicago` now works."]},
    {"version": "1.10.6", "date": "2026-10-30", "title": "Leaner owner alerts",
     "line": None, "internal": True,
     "notes": ["Behind the scenes: owner DMs carry server size and the server count only."]},
    {"version": "1.10.5", "date": "2026-10-30", "title": "Owner setup alerts",
     "line": None, "internal": True,
     "notes": ["Behind the scenes: the owner also gets a DM when a server finishes setup."]},
    {"version": "1.10.4", "date": "2026-10-30", "title": "A new look",
     "line": None,
     "notes": ["Forever Sherpa has a new profile photo and banner."]},
    {"version": "1.10.3", "date": "2026-10-30", "title": "/postnow logging",
     "line": None, "internal": True,
     "notes": ["Behind the scenes: `/postnow` logs what it did."]},
    {"version": "1.10.2", "date": "2026-10-30", "title": "Owner alerts fix",
     "line": None, "internal": True,
     "notes": ["Behind the scenes: owner join and leave DMs now send."]},
    {"version": "1.10.1", "date": "2026-10-30", "title": "Internal releases stay out of What's new",
     "line": None, "internal": True,
     "notes": [
         "Behind the scenes: releases marked internal no longer show in `/whatsnew` or on the What's new page.",
     ]},
    {"version": "1.10.0", "date": "2026-10-30", "title": "Owner alerts",
     "line": None, "internal": True,
     "notes": [
         "Behind the scenes: the bot's owner now gets a DM when a server adds or removes the bot.",
     ]},
    {"version": "1.9.1", "date": "2026-10-30", "title": "Facts check",
     "line": None,
     "notes": [
         "Rulesets now include Roleplay-PvP, which Blizzard added for launch.",
         "Skyborne Wind Blessed is 2% haste after Blizzard's Oct 26 racial tuning (was 3%).",
     ]},
    {"version": "1.9.0", "date": "2026-10-30", "title": "What's new, right in your posts",
     "line": None,
     "notes": [
         "After an update, the next post in your server gets one short 🆕 line about what changed. Admins can turn it off with `/updates`.",
         "`/whatsnew` shows recent changes any time, and there's a What's new page on the website.",
     ]},
    {"version": "1.8.1", "date": "2026-10-29", "title": "Setup that understands you",
     "line": "admins can turn clips off with `/clips`, and `/setup` now understands time zones like \"central\" or \"Helsinki\".",
     "notes": [
         "`/setup` understands time zones the way people type them: `central`, `CST`, `New York`, `UK`, `CET`, `Helsinki`, `UTC-6`. It also suggests matches as you type.",
         "Post times can be written as `noon`, `7p`, `7:30 pm` or `19.30`.",
         "If something still can't be read, the bot tells you what it got and what would work, and changes nothing.",
         "Admin commands used before setup now offer the one-click 📍 Post here button.",
         "Every tip was rewritten to say what to do and why, with duplicates merged and the best ones first.",
     ]},
    {"version": "1.8.0", "date": "2026-10-29", "title": "Turn clips off",
     "line": "Admins can turn the Twitch clips off with `/clips`.",
     "notes": [
         "New `/clips` for admins: turn the Twitch clips under each post off, or back on.",
         "The welcome card lists the settings that make the post fit your server.",
     ]},
    {"version": "1.7.1", "date": "2026-10-28", "title": "A gentler first day",
     "line": None,
     "notes": [
         "Setting up after today's post time no longer sends a late catch-up post. You get a short first look instead, and the full post starts on schedule.",
     ]},
    {"version": "1.7.0", "date": "2026-10-28", "title": "One-click setup",
     "line": None,
     "notes": [
         "When the bot joins a server it says hello with a 📍 Post here button. One click sets up the daily post.",
         "`/setup` uses the channel you're in if you don't pick one.",
         "`/help` shows a ⭐ Start here banner until the server is set up.",
     ]},
    {"version": "1.6.0", "date": "2026-10-27", "title": "Outage alerts and better clips",
     "line": None,
     "notes": [
         "Blizzard's Forever outage, maintenance and fix updates can post in your channel. Admins control it with `/statusalerts`.",
         "Clips: never two from the same streamer, no near-duplicates, and no clips under 20 views.",
         "Fifteen new did-you-knows, and no more repeats inside one post.",
     ]},
    {"version": "1.5.0", "date": "2026-10-27", "title": "More depth",
     "line": None,
     "notes": [
         "Forty new tips, plus new gold and Legacy topics in `/tips`.",
         "New `/dungeons` (Forever's nine new dungeons) and `/addons` (starter picks that work on Forever).",
         "Alliance race lists and racial tips on class cards.",
     ]},
]


def public_notes() -> list[dict]:
    """Releases players see in /whatsnew and on the What's new page (newest first)."""
    return [r for r in RELEASE_NOTES if not r.get("internal")]


def latest_line_since(version: str | None) -> tuple[str, str] | None:
    """(latest version, line) for the newest announced release after `version`, or None."""
    for r in RELEASE_NOTES:
        if version is not None and _vkey(r["version"]) <= _vkey(version):
            return None
        if r["line"]:
            return RELEASE_NOTES[0]["version"], r["line"]
    return None


def _vkey(v: str) -> tuple:
    return tuple(int(x) for x in v.split("."))
