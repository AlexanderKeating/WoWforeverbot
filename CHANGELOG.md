# Changelog

## 1.12.42 (2026-12-26)
Rolling facts check. No new Blizzard hotfix post: news.blizzard.com/en-us/article/24315281 still ends at "December 18, 2026" (copy from Dec 26 04:41 UTC), and Wowhead's blue tracker search and kami-labs.fr's Dec 20 calendar list nothing newer from Blizzard. Icy Veins' news list didn't render.
- **Warrior PvP lines (corrected, classes.py card + tip):** "warriors struggled against kiting classes" → "warriors won just 4 of 15 duels against other classes" in the level-30 beta tournament finals. Neither timesaver.gg/blog/wow-forever-open-duel-tournament-results-warlock nor kami-labs.fr/en/wow-forever/forever-open-resultats-finale/ mentions kiting; both give 4 of 15.
- **Re-verified:** Winter Veil did-you-know (Dec 15 – Jan 2, quests in Orgrimmar and Ironforge, presents under the tree from Dec 25): warcrafttavern.com/forever/news/the-feast-of-winter-veil-holiday-event-has-begun-in-wow-forever/ and destructoid.com/feast-of-winter-veil-in-wow-forever-every-quest-and-reward/.
- **Checked, left unverified (one source only):** Priest 9–12 and Rogue 5–11 tournament records, "six Swiss rounds with 1,380 players" (timesaver.gg only; kami-labs confirms the 36 finalists). Kaymard tip's rewards weren't re-checked.
- **Not added:** featured battleground rotation (Darkspear Islands Dec 29 – Jan 5), Darkmoon Faire Jan 4–11 and Lunar Festival Feb 2 (kami-labs.fr from game files, single source); Winter Veil present contents (destructoid.com only).
- **Base branch:** stacked on facts/2026-12-25 (1.12.41, unshipped; includes 12-22 and 12-23-deep).

## 1.12.41 (2026-12-25)
Rolling facts check. No new Blizzard hotfix post: news.blizzard.com/en-us/article/24315281 is still titled "December 18, 2026" (copy from Dec 24 11:51 UTC; body didn't load), and wowforever.vi.ki, timesaver.gg and foreverchanges.pro list nothing newer from Blizzard. The forum hotfix thread and the Blizzard/Wowhead pages for re-checks couldn't be fetched this run.
- **Mage tuning tip (planned → live, expiry Dec 27 → Dec 31):** "Blizzard is raising … after this week's maintenance" → "since the Dec 22 (US) and Dec 23 (EU) maintenance, base damage is up …". timesaver.gg ("live", Dec 22 US / Dec 23 EU) and maxdps.com/forever/patch-notes/2026-12-22 ("live across every player rank") both say so, and wowforevertalents.com and foreverchanges.pro read the buffs in the current client (1.60.1.71619). Blizzard's hotfix post doesn't list them yet; its Dec 21 post (us.forums.blizzard.com/en/wow/t/2457893) scheduled them for each region's weekly maintenance.
- **New line (did-you-know, datamined):** Shadow Oil, Frost Oil and Dragonbreath Chili no longer gain damage from spell power since Dec 22 (maxdps.com, foreverchanges.pro and wowforever.vi.ki, all from the client or live testing; not in Blizzard's notes).
- **Not added:** +25% mana on drinks and rations, Arcanum of Rapidity haste, pet attack power vs creature types, Sniper Shot shared cooldown (client finds, no Blizzard notes; can revisit if Blizzard lists them).
- **Re-verified:** none this run. Blizzard, Wowhead and MMO-Champion pages for the Winter Veil and Hardcore lines refused the fetch; `due 15` still lists only countdown-only deep dives and beta tournament lines.
- **Base branch:** stacked on facts/2026-12-23-deep (1.12.40, unshipped; includes facts/2026-12-22).

## 1.12.40 (2026-12-23, deep pass)
Rolling facts check, Wednesday deep pass. No new Forever hotfix notes found since Dec 18: us.forums.blizzard.com/en/wow/raw/2403040/1's newest section is still Dec 18 (news.blizzard.com/en-us/article/24315281 refused the fetch this run), and Icy Veins' changelog, patchbot.io and Warcraft Tavern list nothing newer. The Dec 22 Mage tuning isn't confirmed live yet: every copy read (endgametools.com, gamerfuzion.com, classicwowforever.com, Icy Veins, Warcraft Tavern) still calls it planned; endgametools.com says US realms Dec 22 and EU realms Dec 23. foreverchanges.pro reads the buffs in the Dec 22 client (datamined, no Blizzard notes).
- **Mage tuning tip (expiry Dec 24 → Dec 27):** kept as planned, so it runs through this week's maintenance in every region. Tomorrow's run moves it to "since" once Blizzard's hotfix post confirms it.
- **New line (gold deep dive):** Blizzard has no plans for a WoW Token or level boosts in Forever (Clay Stone's BlizzCon interviews: gamesradar.com and warcrafttavern.com/forever/news/wow-forever-no-plans-for-wow-token-or-character-boosts/). gamerfuzion.com says Stone repeated it on X on Dec 21 after "WoW Token" item entries turned up in game data; one source, so the line keeps to the BlizzCon statement and leaves out the data find. It opens the gold card because later positions reshuffled a past sample date in test_detail_levels.
- **Deep pass, Mage (the only class tuned this week):** the buffs are base-damage percentages, and the Mage card, /keybinds layout and rotations carry no damage numbers, so nothing to change.
- **Re-verified (2 Mage card lines):** Heating Up (method.gg Fire talents: crits cut the next Pyroblast's cast by 25%, up to 3 stacks; Warcraft Tavern's Fire guide). Arcane line: warcraft.wiki.gg puts Missile Barrage in tier 2, Arcane Blast in tier 3 and Arcane Wrath in tier 4 (needs Arcane Blast), which matches the card's point numbers (11th and 16th point); Warcraft Tavern's Arcane build takes them in that order. This settles the "(16)" question left open on Dec 22.
- **Deep pass, raids:** searches turned up no roadmap or raid post newer than the Dec 18 team letter (which says future content comes in the new year), so RAIDS_SHORT, KEY_DATES and NEXT_UP are unchanged.
- **Not added:** Dreamless Sleep and Lily Root +25% healing, Sniper Shot, Volley and Sonya Darkhallow Shadow Spheres changes (foreverchanges.pro only, read from the client, no Blizzard notes).
- **`due 40`:** still only countdown-only deep dives and the beta tournament lines (never posted after launch), as in earlier runs.
- **Base branch:** stacked on facts/2026-12-22 (1.12.39, unshipped).

## 1.12.39 (2026-12-22)
Rolling facts check. No new Forever hotfix notes since Dec 18: news.blizzard.com/en-us/article/24315281 is still titled "December 18, 2026" (copy from Dec 21 21:57 UTC), wowforever.vi.ki and skill-capped.com list nothing newer, and news.blizzard.com/en-us/article/24315749 ("Hotfixes: December 21") is retail and Classic only. New Blizzard post: Kaivax's "Mage Tuning Incoming - December 22" (us.forums.blizzard.com/en/wow/t/mage-tuning-incoming-december-22/2457893, Dec 21 18:54 UTC; classicwowforever.com/news/wow-forever-mage-fire-arcane-damage-buffs/ and mmo-champion.com/content/14804 match), with this week's maintenance and to be confirmed in the hotfix notes once live.
- **New line (leveling tip, expires Dec 24):** re-test Fire and Arcane spell choices after the planned Mage buffs: base damage on Arcane Wrath +19%, Arcane Blast +14%, Arcane Missiles and Fireball impact +13%, Scorch +12%, Pyroblast impact +11%, Fire Blast +9%; more Mage changes expected in January. Tomorrow's run moves it to "since" once the hotfix post confirms it. It sits in leveling tips because a new did-you-know reshuffled a past sample date in test_detail_levels.
- **Arcane Wrath did-you-know (corrected):** "a new Arcane Wrath talent that adds spell power equal to 5% of max mana" → a slow Arcane bolt that counts 5% of max mana as extra spell damage. The talent is a damage spell, not a passive (theforeverera.com, wowforevertalents.com and talentsforever.com tooltips; Blizzard's new tuning post also buffs its damage).
- **Expiry extended to Dec 30:** Rogue poisons and Blinding Powder bind-on-pickup (no hotfix section through Dec 18 lifts it; theclick.gg gives no removal date), and the epic PvP gear tip (still not in hotfix notes through Dec 18; classicwowforever.com, Warcraft Tavern, kami-labs.fr and leprestore.com all still call it planned).
- **Re-verified (8 Mage lines):** Frostfire Bolt, Heating Up, Cone of Cold, Comprehension (card, tip, did-you-know), Frost Nova into Ice Lance, Fingers of Frost burst, against Blizzard's Mage and Shaman deep dive (news.blizzard.com/en-us/article/24302097) and Icy Veins' copy. Picked by hand: `due 15` still lists only countdown-only deep dives and the beta tournament lines.
- **Not confirmed, left unchanged:** the Mage card's "Arcane Wrath (16). Missile Barrage is now an early talent." Blizzard's October deep dive names Missile Barrage as the 16-point Arcane talent and doesn't mention Arcane Wrath; talent sites put Arcane Wrath at 15 points (quoting a Blizzard "16-point" note) and Missile Barrage in row 2. Needs a look at the live talent tree. Also not mentioned by the deep dive: Ice Lance's cooldown shared with Fire Blast.
- **Not added:** a Dec 21 client hotfix with no Blizzard notes (foreverchanges.pro only) and 1.60.2 PTR build finds (datamined, one source).
- **Base branch:** origin/main (1.12.38; every earlier facts branch is merged).

## 1.12.38 (2026-12-20)
Rolling facts check. No new Blizzard hotfixes since the last run: the newest section of news.blizzard.com/en-us/article/24315281 is still Dec 18, and no Forever blue posts dated Dec 19 or 20 turned up (bluetracker.gg, theforeverera.com, warcrafttavern.com/forever; copies from early Dec 20, and the US/EU forums' own listings were only partly readable). Picked up late: "PTR Patch 1.60.2 Development Notes" (eu.forums.blizzard.com/en/wow/t/ptr-patch-1602-development-notes/651768, Kaivax, Dec 16), which puts Hardcore on the PTR.
- **Barrow Deeps bosses (corrected, two lines):** "Names in the client include the Deepscar Matriarch" → the live encounters. Neither Icy Veins' nor Warcraft Tavern's Barrow Deeps guide lists a Deepscar Matriarch. Blizzard says eight bosses (worldofwarcraft.blizzard.com/news/24320506), both guides list nine encounters, so the did-you-know says who counts what. The raid deep dive line is no longer marked datamined and names them; Hyjal Summit's 13 match Warcraft Tavern's guide.
- **Onyxia did-you-know (updated):** "returns … on Dec 9, with the classic Drakefire Amulet attunement" → "came back …"; the amulet has to be carried, not equipped (same Blizzard article).
- **New line (Legacy tip, expires Jan 17):** try Hardcore on the PTR, with Blizzard's warning that it can go offline without notice. Install steps from Kaivax's Dec 15 PTR post (classicwowforever.com/blue-tracker copy), Hardcore from the Dec 16 notes and Warcraft Tavern.
- **New line (did-you-know, datamined, expires Jan 17):** Sunder Armor and Expose Armor share one Sundered Armor debuff on the PTR (foreverdb.net and foreverchanges.pro, both read from the client; no Blizzard notes).
- **Not added:** other 1.60.2 PTR finds with one source (cheaper camp crafts, Warrior Bastion, PvP achievements worth 0 Legacy Points, account titles, the Hardcore challenge list).
- **Kept:** epic PvP gear tip (expires Dec 23). The Dec 16–18 hotfix posts still don't list it. endgametools.com reads the new item levels in server data, and classicwowforever.com has a "232 items from 65 to 68" headline whose article wouldn't open. Rogue poisons bind-on-pickup (expires Dec 23).
- **Re-verified (12 did-you-knows, none checked before):** Barrow Deeps entrances, Hyjal's setting, three Darkspear Islands lines, five racial lines and two 2027 roadmap lines. Sources are in the ledger. Picked by hand: `due 15` still lists only countdown-only deep dives and the beta tournament lines.
- **Not confirmed, left unverified:** Cannibalize mana and Will of the Forsaken's missing immunity (Icy Veins only), Dwarf beast damage, Stoneform, Plainsrunning's mounted speed, the Darkspear "neutral flag" comparison.
- **Base branch:** origin/main (1.12.37; every earlier facts branch is merged).

## 1.12.37 (2026-12-19)
Rolling facts check. New Blizzard posts: "WoW: Forever Hotfixes - December 18, 2026" (news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-18-2026; Wowhead news 384307 and classicwowforever.com copies match), "A Letter From the WoW Forever Team" (eu.forums.blizzard.com/en/wow/t/652370, Kaivax, Dec 18 Pacific) and, missed by earlier runs, the Forever section of "The Festive Feast of Winter Veil Fun Has Begun!" (news.blizzard.com/en-us/article/24315750). No Dec 19 section yet.
- **Missing Apprentice Riding (travel tip, replaced):** "Summon the class mount once → since Dec 8 that grants the missing skill" → the four NPCs that teach it free since Dec 18.
- **Class mount quest (travel tip, corrected):** "in the beta it gave the class mount, so you only pay for riding" → Apprentice Riding comes free with the level-40 class quest. Blizzard's Dec 8 and Dec 18 posts treat a missing skill after the quest as a bug. No longer a datamined/beta line.
- **Epic PvP gear tip (reworded, still expires Dec 23):** "Not live yet" → "hotfix posts through Dec 18 don't list the change yet". endgametools.com says it saw the new item levels in server data on Dec 16; one source, and Blizzard hasn't confirmed it.
- **New lines:** camping tip (Mana Well pauses under Blessing of Wisdom and resumes); leveling tip (Shadowshard Fragments and the Reliquary of Tyr shared in groups); raid deep dive (Sonya Darkhallow's Cache of the Wardens and combat fixes); leveling tip and did-you-know for Winter Veil (both expire Jan 2); did-you-know on the team letter.
- **Not added:** Iron Will fix, Gadgetzan spell fix, Winter Wonderform fix, creature-specific Attack Power set bonuses (Blizzard names no sets), Alterac Valley's Hardpacked Snowballs, winter hat bosses and the Winter Veil Disguise Kit (guides only, and some say their data follows Classic or disagree).
- **Kept:** Rogue poisons bind-on-pickup (expires Dec 23; no fix posted through Dec 18).
- **Re-verified (17 lines):** 13 camping lines against news.blizzard.com/en-us/article/24301516, wow-professions.com, Warcraft Tavern and Icy Veins; 4 riding lines against Warcraft Tavern and Method. Picked by hand: `due 15` still lists only countdown-only deep dives and the beta tournament lines (one source).
- **Not confirmed, left unverified:** "every profession crafts three camp items" (wow-professions.com says Cooking has two; one source).
- **Base branch:** stacked on facts/2026-12-18 (1.12.36, unshipped), which stacks on 12-17, 12-16-deep, 12-15 and 12-14.

## 1.12.36 (2026-12-18)
Rolling facts check. New Blizzard posts: "WoW: Forever Hotfixes - December 17, 2026" (news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-17-2026; Wowhead blue tracker and mmo-champion.com/content/14797 match) and "The World of Warcraft: Forever Hardcore Ruleset Goes Live February 4" (news.blizzard.com/en-us/article/24319210, Dec 16; missed by the Dec 17 run). The Hardcore article itself wouldn't open this run; it was read in the mmo-champion.com/content/14793 and Wowhead (forever/news/384264) reposts, which match. mmorpg.com gives the year as 2027.
- **Wild King (corrected):** "-60% health" → "-40%" in the "Softer again" raid line and the 1.12.35 release note. Blizzard's Dec 17 post says the 60% was a typo and 40% was intended.
- **Hardcore date:** "Winter 2026" / "winter 2026–27" / "later" → Feb 4, 2027, 3 PM Pacific / 5 PM Central, in KEY_DATES (moved out of LATER), NEXT_UP, two rundowns, the ruleset deep dive and the raid roadmap text.
- **Hardcore Legacy Points (corrected):** "points earned there count everywhere" → only points from challenges shared with other rulesets carry over; the 12 Hardcore-only points at launch don't. Legacy tip and deep dive.
- **Hardcore did-you-know (expires Feb 4):** "A Hardcore character who dies can transfer to another ruleset, even PvP" → adds the launch time, battlegrounds off, and no way back.
- **New lines (Dec 17 hotfixes):** gold tips (double herbs per node and 1–3% bonus Black Lotus; Formula: Enchant Bracer - Agility no longer bind-on-pickup); travel tip (Venomhide Ravasaur without Raptor Riding, 3-second cast); raid deep dive (Fallen Warden's ghost teleport in Barrow Deeps).
- **Placement note:** the Enchant Bracer tip sits in gold rather than professions because another professions tip reshuffled a past sample date in test_detail_levels.
- **Not added:** Conqueror of the Deeps credit fix, mana potion drop rates (no numbers for food), 5-silver cooking recipes (post doesn't say whether that's the buy or sell price), Camp Chair stacking fix, Darkmoon Card: Heroism, Arcane Mage and Rain of Fire fixes, Winter Hats, encounter resets, Self-Found and /pvp rules.
- **Kept:** epic PvP gear plan and Rogue poisons bind-on-pickup (both expire Dec 23; the Dec 17 post mentions neither).
- **Re-verified (31 lines that still post):** 24 Legacy and Hardcore lines against news.blizzard.com/en-us/article/24307383 and Icy Veins' Legacy guide (plus the Hardcore post), and 7 PvP rank lines against news.blizzard.com/en-us/article/24303316. `due 15` still lists only countdown-only deep dives and the beta tournament lines (one source), so these were picked by hand.
- **Not confirmed, left unverified:** Alterac Valley at level 51 (Warcraft Tavern's table says 50, its text says 51), and the Darkspear Islands reputation lines.
- **Base branch:** stacked on facts/2026-12-17 (1.12.35, unshipped), which stacks on 12-16-deep, 12-15 and 12-14.

## 1.12.35 (2026-12-17)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 16, 2026" (Kaivax, us.forums.blizzard.com/en/wow/t/2403040/27; Wowhead blue tracker and bluetracker.gg copies of news.blizzard.com/en-us/article/24315281 carry the same Dec 16 section). It is the "Additional Raid Adjustments" announced Dec 16, now live with numbers, plus Snowball, Hyjal Berries and "In Dreams" fixes.
- **Raid deep dive "Softer again" (expiry removed):** "further cuts … rolling out from Dec 16. No percentages yet" → "Dec 15–16: non-boss enemies lost 15% health twice plus 10% melee damage; Wild King -60% health, Ravus and Darlissa and the Time-Lost Battalion -40%, Onyxia -33%, Well of Sorrow enrage +60 s". Umbrinoth note kept.
- **Anara Chillwind line:** "Lunar Mark hits 5 targets instead of 6 on a longer cooldown" and "-35% Singularity/Starfall/Lunar Venting" → "Singularity and Starfall resistible since Dec 11; after Dec 15–16 Lunar Mark hits 3 targets, Lunar and Umbral Expulsion 10 yards (was 20), Singularity ticks every 1 s (was 0.5 s)". Dec 15 (5 → 4) and Dec 16 (Lunar Mark targets → 3) made the old count wrong.
- **New line (raid deep dive):** Council of Thorns: Lady Starsong's Astral Influence, Starsurge and Arcane Wrath no longer avoidable by line of sight; Dire Cat Form deals half damage; Hurricane and Rake tick every 3 s.
- **New line (leveling tip):** "In Dreams" can be turned in to Tirion in Eastern Plaguelands if he's unavailable in Western Plaguelands.
- **Not added:** individual boss percentages beyond the headline ones, Snowballs no longer trigger other effects, Hyjal Berries from Hyjal Bears and Deadwood Furbolgs (no source says what they're for), Fury Enrage crit fix (the existing line already describes the intended behaviour).
- **Kept:** epic PvP gear plan (expires Dec 23; Dec 16 post doesn't mention it), Rogue poisons bind-on-pickup (expires Dec 23).
- **Re-verified:** `due 15` is the same countdown-only numbered deep dives plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Nothing past its expiry.
- **Base branch:** stacked on facts/2026-12-16-deep (1.12.34, unshipped), which stacks on 12-15 and 12-14.

## 1.12.34 (2026-12-16)
Rolling facts check, Wednesday deep pass. New Blizzard posts since the last run: "WoW: Forever Hotfixes - December 15, 2026" (news.blizzard.com/en-us/article/24315281; Wowhead blue tracker and mmo-champion.com/content/14787 copies match, icy-veins.com and bluetracker.gg too), which confirms the Dec 15 class tuning is live and adds raid trash health cuts; Kaivax's "WoW: Forever Additional Raid Adjustments - December 16" (us.forums.blizzard.com/en/wow/t/2452302, Dec 16 02:13 UTC); Kaivax on PvP items (us.forums.blizzard.com/en/wow/t/2450860/2 and eu.forums.blizzard.com/en/wow/t/650468/66, Dec 15 03:21 UTC); and the Patch 1.60.2 PTR opening (us.forums.blizzard.com/en/wow/t/2452142, contents not announced).
- **Class tuning lines (planned → live, expiry removed):** Holy Paladin (adds Infusion of Light: no charges, -1 s Holy Light cast for 15 s), Priest, Restoration Shaman (adds Tidal Focus 2–10%, was 1–5%), each now "Since Dec 15, …".
- **Arms pvp tip (planned → live):** adds Spearing Strike cooldown 15 s (was 20); physical absorb examples.
- **Shaman card:** Riptide "12-second cooldown" → "instant first tick, 8-second cooldown since Dec 15".
- **The Wild King Must Die (expiry removed):** "gives no rewards right now … fix next week" → "has given a reward since Dec 15; earlier finishers claim it from Rix Xizzix (Lost and Found, Booty Bay)".
- **New line (raid deep dive, expires Dec 23):** Dec 15 non-boss enemies -15% health in Barrow Deeps and Hyjal Summit; further health and damage cuts to almost every encounter announced, rolling out from Dec 16, no percentages yet; Umbrinoth excluded as an optional challenge.
- **New line (pvp tip, expires Dec 23):** planned epic PvP armor iLvl 68 (chests/legs 70), Rank 14 weapons iLvl 68 with more Stamina; not live yet.
- **New line (did-you-know):** Fury Enrage rework (30% for 2–10% when hit, 100% for 5–25% when crit, 12 s).
- **Retired (expired Dec 15):** short first Americas raid week; Priest/Hunter talent refund tip.
- **Not added:** Light's Vigil -20% mana, Purification cast time, Iron Will 3-point talent, individual boss nerfs, Shaper's Terrace Tarnished Undermine Reals, Beren's Peril respawn, 4-piece proc fixes, 1.60.2 PTR finds (Skyborne SD models, streamer mode: Warcraft Tavern only, one source).
- **Kept:** Rogue poisons and Blinding Powder bind-on-pickup (expires Dec 23; classicwowforever.com still lists it as not fixed).
- **Deep pass:** class cards, /keybinds and rotations re-checked for Paladin, Priest, Shaman and Warrior (only the Riptide card line needed a change). Raid lines, KEY_DATES and NEXT_UP re-checked: no new unlock dates or Hardcore date from Blizzard.
- **Re-verified:** `due 40` is the countdown-only numbered deep dives (no longer post) plus the Priest/Rogue/Warrior beta tournament card lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-15 (1.12.33, unshipped), which stacks on facts/2026-12-14 (1.12.32).

## 1.12.33 (2026-12-15)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 14, 2026" (news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-14-2026; us.forums.blizzard.com/en/wow/t/2403040; Kaivax, Dec 14 17:09 PT per classicwowforever.com; wowhead.com/forever/blue-tracker and wow.gg/guides/wow-forever-hotfixes-14-12-26 copies match). Raid gear improved, Winter's Chill rework, Underdusk Frenzy nerf, Well of Sorrow and Power Overwhelming fixes, extra guards at the Summit of Eternity flight point. Kaivax also replied in the raid items thread (us.forums.blizzard.com/en/wow/t/2447823/389, Dec 14 13:12 PT, quoted by icy-veins.com and classicwowforever.com) that the change is live. No Dec 15 section yet: the Dec 15 class tuning is still unconfirmed.
- **Raid loot line (updated, expiry removed):** "Blizzard plans to rework most Barrow Deeps and Hyjal Summit drops with the Dec 14 hotfixes … hang on to raid drops until it lands" → "Raid loot update, Dec 14: Blizzard improved most drops from Barrow Deeps, Hyjal Summit and Onyxia's Lair; first-half boss items more useful, later bosses also modest item-level increases." No item-level numbers published.
- **New line (raid deep dive):** Underdusk Frenzies' melee significantly reduced; Well of Sorrow casting fix with Power Overwhelming + Clearcasting; Power Overwhelming no longer carried outside the raid.
- **New line (did-you-know):** Winter's Chill chance from Frostbolt scales with cast time (Blizzard's 40%/50% examples).
- **New line (pvp tip):** extra guards near the Summit of Eternity flight master in Hyjal.
- **Not added:** Miranda Breechlock Horde dialog fix, "The True Masters" NPC availability (narrow).
- **Expiry extended to Dec 23:** Rogue poisons and Blinding Powder bind-on-pickup (Dec 14 doesn't lift it; classicwowforever.com still lists it as unfixed).
- **Kept:** Dec 15 class tuning lines and Arms tip (expire today, still "planned"; the opening post of us.forums.blizzard.com/en/wow/t/2447984 couldn't be re-read this run, only the Warrior reply), The Wild King Must Die (expires Dec 18; still unfixed).
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-14 (1.12.32, unshipped).

## 1.12.32 (2026-12-14)
Rolling facts check. No new Blizzard hotfix post since Dec 11 (worldofwarcraft.blizzard.com/en-us/news/24315281 is still titled "December 11, 2026"; classicwowforever.com's blue tracker shows its last Blizzard post at Dec 11 21:56 PT). Earlier runs missed one Blizzard post: Kaivax's "WoW Forever Raid Items Update Incoming" (us.forums.blizzard.com/en/wow/t/2447823, Dec 12; copied by bluetracker.gg and classicwowforever.com). It says most raid drops change with hotfixes expected Monday Dec 14: more useful items from first-half bosses, plus modest item-level increases from latter-half bosses, and asks raiders to hold on to drops. No item numbers in the text (the examples are screenshots). Nothing in the bot contradicts it.
- **New line (raid deep dive, expires Dec 16):** raid loot update planned with the Dec 14 hotfixes; hang on to raid drops.
- **Kept:** Dec 15 class tuning lines and Arms tip (expire Dec 15; still "planned", no hotfix post confirms them yet), Rogue poisons bind-on-pickup (expires Dec 16; classicwowforever.com still lists "Rogue poisons and Blinding Powder tradeable again" as not fixed), The Wild King Must Die (expires Dec 18; still listed as not fixed).
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Nothing past its expiry.
- **Base branch:** built on main (facts/2026-12-13 was merged Dec 13). facts/2026-10-28, 10-30b and 11-01 remain unmerged but are pre-launch and superseded.

## 1.12.31 (2026-12-13)
Rolling facts check. No new Blizzard hotfix post since Dec 11 (news.blizzard.com/en-us/article/24315281 is still titled "December 11, 2026"; forum thread us.forums.blizzard.com/en/wow/t/2403040 has nothing dated Dec 12+). New Blizzard post: Kaivax's "WoW Forever Class Tuning Incoming - December 15" (us.forums.blizzard.com/en/wow/t/2447984, Dec 12 05:55 UTC, after the Dec 12 run), planned "with scheduled weekly maintenance next week" and to be confirmed in the hotfix post once live. Nothing in the bot contradicts it yet: the Shaman card's "Riptide … 12-second cooldown" stays true until the change lands (update it on the Dec 16 deep pass once the hotfix post confirms it); the Arms Spearing Strike card line (dismount, double damage on riders) stays true.
- **New lines (did-you-know, expire Dec 15):** Holy Paladin (Holy Shock base healing +100%, Oath of Light max-level bonus 345 → 600 on Holy Shock and 175 → 350 on Flash of Light, Oath of Light free, Illumination 50% → 70%); Priest (Soul Warding PW:S discount 15% → 60%, Penance base healing +100%, Power Infusion always also on the Priest and boosts PW:S); Restoration Shaman (Riptide cooldown 12 → 8 s, initial tick, spell power per tick 10% → 20%, Chain Heal bonus 25% → 50%, Mana Tide +25%).
- **New line (pvp tip, expires Dec 15):** Arms: Spearing Strike generates 15 Rage instead of costing 15 and gets its bonus vs physical absorbs; Mortal Strike 100% → 150% weapon damage.
- **Not added:** Light's Vigil -20% mana, Infusion of Light rework, Purification cast-time and Tidal Focus changes, Fury Enrage rework, Iron Will 3-point talent (kept to four lines; candidates once live).
- **Kept:** Rogue poisons bind-on-pickup (expires Dec 16), short first Americas raid week and Priest/Hunter talent refund (expire Dec 15), The Wild King Must Die (expires Dec 18): nothing new touches them.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Nothing past its expiry.
- **Base branch:** built on main (facts/2026-12-12 was merged Dec 13). facts/2026-10-28, 10-30b and 11-01 remain unmerged but are pre-launch and superseded.

## 1.12.30 (2026-12-12)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 11, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040; seramate.com's blue tracker copy matches). Low-rank absorb and Drain Life buffs for leveling, Anara Chillwind tuning in Hyjal Summit, cheaper raid consumables with longer elixirs, and a better Damaged Undermine Supply Crate. Nothing in the bot contradicted it (checked Power Word: Shield, Mana Shield, Ice Barrier, Drain Life, elixir, flask and Hyjal lines; class cards and keybinds only name the spells).
- **New line (leveling tip):** Priest/Mage/Warlock: Power Word: Shield ranks 1–6 +30%, Mana Shield ranks 1–4 and Ice Barrier ranks 1–2 +20%, Drain Life ranks 1–4 +20%; max ranks unchanged.
- **New line (professions tip):** Flask of the Titans 20 Gromsblood (was 30) and 6 Stonescale Oil (was 10); all 30-minute stat elixirs now last 1 hour.
- **New line (raid deep dive):** Anara Chillwind: Singularity, Starfall and Lunar Venting -35%, Singularity and Starfall resistible, Lunar Mark 5 targets (was 6) with a longer cooldown.
- **New line (did-you-know):** Damaged Undermine Supply Crates: higher yields weighted to raiding herbs, Dark Rune and Death Lotus added; Raw Winter Squid, Stonescale Eel, Devilsaur Leather and Huge Emerald removed.
- **Not added:** Fire Ward/Frost Ward low-rank buff, Winterfall/Distilled Firewater 30 minutes, Crystal Vial swaps and the rest of the reagent list, no Malleable Essence of Nature from disenchanting crafted raid items, two enemies removed outside the Barrow Deeps portal (narrow).
- **Kept:** Rogue poisons and Blinding Powder bind-on-pickup (expires Dec 16) and The Wild King Must Die line (expires Dec 18): the Dec 11 post doesn't touch either.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Nothing past its expiry.
- **Base branch:** stacked on facts/2026-12-11 (1.12.29, unshipped), which stacks on 12-10, 12-09-deep, 12-08, 12-07, 12-06, 12-05, 12-04 and 12-02-deep.

## 1.12.29 (2026-12-11)
Rolling facts check. Two new Blizzard posts since the last run: "WoW: Forever Hotfixes - December 10, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040) and Kaivax's "WoW Forever Raid Adjustments – December 10" (us.forums.blizzard.com/en/wow/t/2446356, 15:20 PT; copied by classicwowforever.com's blue tracker). Raid tuning for Barrow Deeps and Hyjal Summit, a Warsong Gulch honor bump, Hunter trap fixes and Blackrock Spire changes. Nothing in the bot contradicted it (checked Frost Trap, Warsong Gulch, Blackrock Spire, Valthalak, Ruins of Lordaeron, Wild King and raid lines).
- **New lines (raid deep dive):** "Softer since Dec 10": all enemies in Barrow Deeps and Hyjal Summit -25% melee damage, many early and mid bosses -10–20% health, with Blizzard's goal (groups clearing UBRS, Strat, Scholo and Shaper's Terrace should progress on a first visit); The Wild King Must Die gives no rewards yet, fix planned next week and rewards granted later to anyone who finishes it first (expires Dec 18).
- **New lines (pvp tips):** Warsong Gulch flag capture 80 → 180 honor; Hunters in premades can stack Explosive/Frost Traps on one target, Explosive Trap hits reliably and triggers Entrapment.
- **New line (did-you-know):** Rend Blackhand, Pyroguard Emberseer and Lord Valthalak now Elite; Chromatic Elite Guards respawn with General Drakkisath.
- **Not added:** Ghoul Plague reduced in Ruins of Lordaeron (no numbers), individual boss damage changes, Felblood Scar Ashen Acolyte, Riverglades Murloc Tideskimmer, Draconic Infused Emblem unique-equipped, "Suntara Stones" quest fix (narrow). The trap line was first a did-you-know; moved to a pvp tip because two new did-you-knows reshuffled a past sample date in test_detail_levels.
- **Kept:** Rogue poisons and Blinding Powder bind-on-pickup (expires Dec 16): the Dec 10 post doesn't lift it and classicwowforever.com still lists it as unfixed.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Nothing past its expiry.
- **Base branch:** stacked on facts/2026-12-10 (1.12.28, unshipped), which stacks on 12-09-deep, 12-08, 12-07, 12-06, 12-05, 12-04 and 12-02-deep.

## 1.12.28 (2026-12-10)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 9, 2026" (news.blizzard.com/en-us/article/24315281, Kaivax, Dec 9 13:48 PT; reposted by mmo-champion.com/content/14772 and classicwowforever.com's blue tracker). World buffs move from the starter zones to all six capitals, Deflection enchants fixed, Stratholme and quest fixes. Nothing in the bot contradicted it (checked world buff, Darkmoon, Deflection, Stratholme, Bloody Missive and Alcaz lines).
- **New lines (Dec 9 post):** leveling tip (alts: be in a capital when a world buff goes up; Warchief's Blessing and Might of Stormwind no longer reach Durotar, The Barrens, Elwynn, Westfall or Redridge, but they and Rallying Cry of the Dragonslayer now cover all six capitals); did-you-knows: Lesser Deflection and Necklace Deflection give +5 Defense instead of +2; Dathrohan always transforms at 40% and Premium Grimm Tobacco reliably spawns Ezra Grimm; Darkmoon Faire Decks work as of Dec 9.
- **Retired:** Channeler's Ring swap line (expired Dec 9; deleting it no longer trips the tests).
- **Not added:** "The Man in the Iron Chains" turn-in, Paladin Bloody Missive from Bartender Lillian, "Release Them" loot timer, Magregan Deepshadow respawn, "Wet Job" gamepad fix (narrow).
- **Kept:** Rogue poisons and Blinding Powder bind-on-pickup (expires Dec 16): the Dec 9 post doesn't lift it and classicwowforever.com's tracker still lists it as unfixed. The Nov 23 "world buffs drop on raid entry" line stays; Dec 9 doesn't change it.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-09-deep (1.12.27, unshipped), which stacks on 12-08, 12-07, 12-06, 12-05, 12-04 and 12-02-deep.

## 1.12.27 (2026-12-09)
Rolling facts check, Wednesday deep pass. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 8, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040; Wowhead's Forever blue tracker matches). Hunter and Warlock pet changes, the Stamina follow-up for healing and absorb items, a Craftsman's Writ overhaul, the Paladin/Warlock Apprentice Riding fix, and a Touch of the Grave damage cut.
- **Item Restoration tip (retired, was wrong):** "Blizzard switched off Item Restoration on Nov 11 … there's no undo for now" → removed. Blizzard Customer Support said on Nov 16 that "the item restoration service is once again available" (eu.forums.blizzard.com/en/wow/t/642380); the 1.12.13 run missed it.
- **Touch of the Grave (update):** adds "since Dec 8 it hits for 4% of your maximum health instead of 5%" (Blizzard Dec 8).
- **Hunter Dec 4 line (update):** "Summon Hawk does about 25% less" → "Summon Hawk does less (partly restored Dec 8)" (Blizzard: "Fixed Summon Hawk damage having been reduced too much").
- **Warlock class card (update):** pet line adds the Dec 8 change: +25% base health and health scaling, -20% auto-attack damage.
- **Raids (deep pass):** deep dive "Three raids open Dec 9…" → "Three raids, unlocked Dec 9…"; RAIDS_INFO "Raids open" → "Raids unlocked"; Legacy tip drops "once raids open Dec 9". Added: Barrow Deeps' last three bosses need the Brooch of the Wardens (fragments from the first five bosses plus Watchers reputation, amount not given) per shanethegamer.com (Dec 9), wowforever.vi.ki/raids and metammo.com/wow-forever/raids; Blizzard's raid post doesn't mention it. KEY_DATES, NEXT_UP and the Dec 9 callout still match Blizzard's raids post (news.blizzard.com/en-us/article/24320506).
- **New lines (Dec 8 post):** travel tip (Paladin/Warlock missing Apprentice Riding after the level-40 class mount quests: summon the class mount once); professions tip ("You're Hired!" 3,000 rep and "Special Deliveries" 4,000 rep from Dokimi and Marcy Baker); did-you-knows: Hunter/Warlock pets (+25% health, -20% auto attacks, Mend Pet and Health Funnel +25%, Hunter pets use your ranged hit); Healthstones, healing items and absorbs +25%; Craftsman's Writs one-time with more reputation and gold.
- **Retired:** Warlock "Summon Felsteed before Nov 9" tip (expired Dec 9; replaced by the Dec 8 riding tip). The Channeler's Ring swap line stays in the pool and drops out after today via its Dec 9 expiry (deleting it today reshuffles the rotation enough to trip test_detail_levels on a past sample date).
- **Expiry extended to Dec 16:** Rogue poisons and Blinding Powder bind-on-pickup. No Blizzard post through Dec 8 lifts it; classicwowforever.com's blue tracker still lists it as unfixed.
- **Not added:** Revelation enchant with Holy Shock/Light's Vigil, Iceblade Hacker/Defias Enforcer's set procs, profession vendor restocks (Gyrofreeze Ice Reflector, Stormshroud Pants, Mooncloth Boots), paladin quest item fixes, Lesser Arcanum of Constitution +50% (cut to keep the item line short). World buffs not working in raids (sources disagree: vi.ki says no effect, metammo says unconfirmed).
- **Deep pass:** Dec 8 touched Hunter, Warlock and Paladin. Class cards, keybinds and rotations still match (no ability renames; Mend Pet, Health Funnel and Healthstone bindings unchanged). Re-checked the Dec 7 Rogue, Paladin, bear Druid and Shaman lines against vi.ki and shanethegamer's raid-day coverage: consistent.
- **Re-verified:** of the 40 "due" lines, the same countdown-only deep dives that no longer post and the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed. Plus the 9 lines above.
- **Base branch:** stacked on facts/2026-12-08 (1.12.26, unshipped), which stacks on 12-07, 12-06, 12-05, 12-04 and 12-02-deep.

## 1.12.26 (2026-12-08)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 7, 2026" (us.forums.blizzard.com/en/wow/t/2403040/20, Kaivax, Dec 8 01:19 UTC; Wowhead's Forever blue tracker matches). It confirms the Druid, Paladin, Priest, Rogue and Shaman tuning from the "Class Tuning Incoming" post is live, and adds a few non-class fixes. Nothing in the bot contradicted it.
- **Rogue damage line (update):** "Rupture +18%" → "Rupture and Garrote +18%" (Blizzard's live post lists Garrote +18%; it was held back yesterday because Icy Veins dropped it).
- **New lines (Dec 7 post):** leveling tip (Priests and Hunters: check talents, Blizzard removed early-development talents and refunded the points; expires Dec 15), did-you-knows: bind-on-pickup dungeon boss loot, Dire Maul Tribute chest included, only for players present at the kill; Potion of Demon Slaying and Beast Slaying grant ranged attack power; Shadow Weaving 2% → 3% per stack and Improved Mind Flay 10/20% → 18/25%; Lightning Mastery cooldown 3 → 2 minutes.
- **Not added:** Holy Shock +20% healing and Oath of Light, Aggression 10/20/30%, Hemorrhage boosting Rupture/Garrote 40%, Boot Knife, Death Mark cap, Maelstrom Weapon spell hit, Improved Righteous Fury 4/8/12%, item and quest fixes (Deathbone tooltip, Draconic Infused Emblem, Whitemane's Chapeau, Cenarion Herb Bag, Molt drop, Buzzard Gizzards). Candidates for later or narrow.
- **Re-verified:** the Paladin, bear Druid and Call of Thunder lines from 1.12.25 now against Blizzard's live hotfix post. The 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Four lines still expire Dec 9.
- **Base branch:** stacked on facts/2026-12-07 (1.12.25, unshipped), which stacks on facts/2026-12-06, 12-05, 12-04 and 12-02-deep.

## 1.12.25 (2026-12-07)
Rolling facts check. No new Blizzard hotfix post since the Dec 4 one (news.blizzard.com/en-us/article/24315281 is still titled "December 4, 2026"; metammo lists nothing newer). Missed by earlier runs: Kaivax's "Class Tuning Incoming – December 4 & 7" (us.forums.blizzard.com/en/wow/t/2438971; not readable from this run, transcribed by warcrafttavern.com and mmo-champion.com/content/14757, also Icy Veins and timesaver.gg). The Hunter half went live Dec 4 (already in 1.12.23); the Druid, Paladin, Priest, Rogue and Shaman half is due "on Monday, December 7" and wasn't in Blizzard's hotfix list yet at run time. Nothing in the bot contradicted it (checked Seal of Fury, Righteous Fury, Holy Shock, Mutilate, Hemorrhage, Eviscerate, Rupture, Call of Thunder, Lightning Mastery, Maelstrom Weapon, Lacerate, Primal Bite, Mind Flay lines).
- **New lines:** Shaman leveling tip (Elemental: Call of Thunder also halves Lightning Bolt and Chain Lightning mana cost); did-you-knows: Rogue damage pass (Eviscerate +11%, Deadly Poison +35%, Instant Poison +20%, Rupture +18%, Mutilate 100% weapon damage and 50% vs poisoned, Hemorrhage 145%/210% with a dagger); Paladin tanking (Righteous Fury threat 33% → 80%, Seal of Fury absorbs 100% of its damage, Seal/Judgement of Fury and Holy Shield about -18% damage); bear Druid (Natural Reaction up to 10% dodge, more Thick Hide armor, Lacerate 20% per stack, less threat on Maul, Lacerate and Primal Bite).
- **Not added:** Garrote +18% (Icy Veins lists Rupture twice instead), Shadow Weaving 3% and Improved Mind Flay, Holy Shock/Oath of Light, Lightning Mastery 2-minute cooldown, Maelstrom Weapon spell hit and Lightning Bolt bonus, Boot Knife, Death Mark, Aggression, Improved Righteous Fury (kept to four lines; candidates for later).
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired. Four lines expire Dec 9 (Felsteed, Channeler's Ring swap, Rogue poisons bind-on-pickup, Item Restoration).
- **Base branch:** stacked on facts/2026-12-06 (1.12.24, unshipped), which stacks on facts/2026-12-05, facts/2026-12-04 and facts/2026-12-02-deep.

## 1.12.24 (2026-12-06)
Rolling facts check. No new Blizzard hotfix post since the Dec 4 one (Blizzard's hotfix article and forum thread are still titled "December 4, 2026"; wowhead, bluetracker and metammo list nothing newer). Missed by the last two runs: Blizzard's "World of Warcraft: Forever Raids Go Live December 9" (news.blizzard.com/en-us/article/24320506, Dec 3) gives the unlock hour: **Dec 9 at 3:00 pm PST globally**, with all raids resetting weekly (Americas Tuesdays 7:00 am PST, Europe Wednesdays 5:00 am CET).
- **Dec 9 callout:** "all open today" → "all open today at 3 PM PST · 5 PM CST · 6 PM EST · 23:00 UTC" (still not "open" at noon, since the post goes out before unlock).
- **/dates:** "Raids unlock: …" → "Raids unlock, 3 PM Pacific / 5 PM Central: …".
- **FAQ "When do raids open?":** "Dec 9: …" → "Wed, Dec 9: 3 PM PST · 5 PM CST · 6 PM EST · 23:00 UTC. …".
- **Raids deep dive and RAIDS_INFO:** "Three raids open Dec 9" / "Raids open Dec 9" → adds "at 3 PM PST (5 PM CST)".
- **New lines:** raids deep dive: weekly reset Tuesdays 7 AM PST (Americas) / Wednesdays 5 AM CET (Europe), Onyxia included (Blizzard). Did-you-knows: Onyxia is on the weekly reset rather than every five days (Blizzard: "All raids in each region reset at the same time weekly"); the first Americas lockout runs 5 days 16 hours to Tue Dec 15 7 AM PST (Blizzard times; halfbakedwarcraft.com and timesaver.gg both state it), expires Dec 15.
- **Not added:** Barrow Deeps' last three bosses needing the Brooch of the Wardens (timesaver.gg only), world buffs dropping on raid entry (one source).
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-05 (1.12.23, unshipped), which stacks on facts/2026-12-04 and facts/2026-12-02-deep.

## 1.12.23 (2026-12-05)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 4, 2026" (us.forums.blizzard.com/en/wow/t/2403040/19, Kaivax, Dec 5 02:13 UTC; news.blizzard.com/en-us/article/24315281). A Hunter damage reduction across all specs, plus one dungeon and one quest fix.
- **Lone Wolf (correction):** "20% more damage with no pet out" → "15% more damage with no pet out" (Blizzard: 15%, down from 20%).
- **Hunter rotation (Survival):** "Strider Kick at 21 for burst and speed" → adds "(shares a cooldown with Aimed Shot and Multi-Shot)" (Blizzard: tooltips to be updated in a future hotfix).
- **New lines (Dec 4 post):** pvp tip (Strider Kick now shares a cooldown with Aimed Shot and Multi-Shot), did-you-knows: Hunter damage cuts (Arcane Shot about -30%, Hunter's Mark 143 → 90 RAP, Trueshot Aura 100 → 90, Lone Wolf 20% → 15%, Volley 30-second cooldown, Summon Hawk about -25%); Elder Bloodmane's Purge in Blackmaw Hold no longer removes player buffs.
- **Not added:** Reginald Windsor immune to Sap during "The Great Masquerade" (narrow).
- **Kept** the Rogue poisons bind-on-pickup line and Item Restoration tip (expire Dec 9): the Dec 4 post changes neither.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-04 (1.12.22, unshipped), which stacks on facts/2026-12-02-deep (1.12.21).

## 1.12.22 (2026-12-04)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 3, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040/18, Kaivax, Dec 4 00:06 UTC). All bug fixes. Nothing in the bot contradicted it (checked Dire Maul Tribute, Eye for an Eye, Sanctified Judgements, Relentless Strikes, Shank, Preparation, Demonic Aegis, Discombobulator, Stratholme, Tastyfish lines).
- **New lines (Dec 3 post):** pvp tip (Discombobulator Ray now dismounts its target), did-you-knows: Dire Maul Tribute buffs drop on death; Preparation resets Shank's cooldowns and Relentless Strikes no longer acts as 5/5; Tastyfish schools keep spawning until the Fishing Extravaganza ends.
- **Not added:** Retribution Eye for an Eye and Sanctified Judgements/Benediction fixes, Demonic Aegis armor on instance transitions, Rivendare's portcullis, Stormwind Crier line, "A Crumpled-Up Note" for Horde (narrow or obvious to veterans).
- **Kept** the Rogue poisons bind-on-pickup line and Item Restoration tip (expire Dec 9): the Dec 3 post changes neither.
- **Re-verified:** the 15 "due" lines are the same countdown-only deep dives that no longer post plus the Priest/Rogue/Warrior beta tournament lines (one source); nothing changed or retired.
- **Base branch:** stacked on facts/2026-12-02-deep (1.12.21, unshipped).

## 1.12.21 (2026-12-02)
Rolling facts check, Wednesday deep pass. New Blizzard post since the last run: "WoW: Forever Hotfixes - December 1, 2026" (us.forums.blizzard.com/en/wow/t/2403040, Kaivax; news.blizzard.com/en-us/article/24315281), matched line for line by patchbot.io (articles/2455-hotfixes-december-1-2026). Nothing in the bot contradicted it (checked Stamina, potions, bandages, Fingers of Frost, Heating Up, Frostfire Bolt, Hack and Slash, Windfury Totem, Demonic Sacrifice, Wrack, Bane of Havoc, Soulstone, Demoralizing Roar, Feral Charge lines).
- **Touch of the Grave (update):** "15-second internal cooldown, down from 25" → adds "since Dec 1 it can't trigger on targets in breakable crowd control or roots, like Frost Nova" (Blizzard: "can no longer activate on targets affected by breakable crowd control or roots").
- **New lines:** leveling tip (outdoor enemies +20% damage; food, bandages and potions +25% health, drinks +25% mana), pvp tip (Frigid Power is now Magic and dispellable), did-you-knows: Stamina 15 health per point above 20 (Blizzard: about 25% more health leveling, about 35% at 60 in dungeon/Honor gear); level 50+ dungeon enemies +10% damage, lower dungeons unchanged by this pass.
- **Not added:** class bug fixes (Clearcasting, Pyroblast, Fingers of Frost per Blizzard wave, Spirit of Redemption Soulstone, Shadow Focus, Sap weapon skill, Windfury Totem AP, succubus crit, Bane of Havoc retarget), Magician's Cord for Priests/Warlocks, Don Rodrigo's/Don Julio's Band, dungeon respawn and quest fixes, cooking/engineering reagents (narrow or obvious to veterans).
- **Expiry extended to Dec 9** for the Rogue poisons bind-on-pickup line and the Item Restoration tip: the Dec 1 post changes neither.
- **Deep pass:** class cards, keybinds and rotations for the classes the Dec 1 post touched (Druid, Mage, Priest, Rogue, Shaman, Warlock) still match; every change there is a bug fix. Raid lines (RAIDS_SHORT, DEEP_DIVES["raids"], KEY_DATES) re-checked: Barrow Deeps, Hyjal Summit and Onyxia's Lair on Dec 9 per timesaver.gg and hardcorehelper.com quoting Blizzard (news.blizzard.com/en-us/article/24303009). Blizzard still hasn't announced an unlock hour.
- **Re-verified** 2 of the 40 "due" lines (Dec 9 raid trio, Onyxia attunement). The rest are countdown-only deep dives that no longer post, plus the Priest/Rogue tournament records (one source).
- **Base branch:** built on main (facts/2026-11-28 was merged Dec 1). facts/2026-10-28, 10-30b and 11-01 remain unmerged but are pre-launch and superseded.

## 1.12.20 (2026-11-28)
Rolling facts check. No new Blizzard hotfix post since the last run: Blizzard's hotfix article (news.blizzard.com/en-us/article/24315281) and the forum thread (us.forums.blizzard.com/en/wow/t/2403040) still end at November 25; space4games' week in review (updated Nov 28) lists nothing newer.
- **Earthbound (correction, 2 lines).** "Earthbound (Elemental, 16) makes Earthbind Totem root nearby enemies for 5 seconds" → "Earthbound (Elemental) turns Earthbind Totem's slow into a root". Icy Veins' Forever Elemental guide ("the root effect provided by Earthbound") and Warcraft Tavern's ("an AoE immobilize if talented") confirm the root; only conquestcapped gave 5 seconds, and nobody confirms the tier. wow.gg instead names a 2-point Enhancement talent "Earth's Grasp" with a 5-second immobilize, so the details stay out until a Blizzard or second source settles them. The talents list still says "Earthbound (Elemental, 16)".
- **Not added (one source only):** Night Watchman's Torch usable while mounted and shapeshifted again (Wowhead, about Nov 27, citing a player on X; no Blizzard note). The Dec 1 Grrgle Twitch drop is a retail housing item, not Forever.
- **Re-verified** 1 of the 15 "due" lines (Earthbound, above). The rest are countdown-only deep dives that no longer post and the Priest/Rogue tournament records, still on one source.
- **Base branch:** stacked on facts/2026-11-27 (1.12.19, unshipped), which stacks on facts/2026-11-26, facts/2026-11-24 and facts/2026-11-23.

## 1.12.19 (2026-11-27)
Rolling facts check. No new Blizzard hotfix post since the last run: the newest is still "WoW: Forever Hotfixes - November 25, 2026" (us.forums.blizzard.com/en/wow/t/2403040, post #16, Nov 26 00:25 UTC). mein-mmo's "Hotfixes from November 26" article is the same Nov 25 batch (published 06:57 UTC Nov 26), and wowforever.news (updated Nov 27) lists no newer Blizzard post, Item Restoration change or raid unlock time. No bot text changed.
- **Re-verified** 1 of the 15 "due" lines: "Thunder Clap works in Defensive Stance; Rend and Thunder Clap now scale with Attack Power" against Blizzard's Priest & Warrior deep dive (news.blizzard.com/en-us/article/24301514: Thunder Clap "Useable in Defensive Stance", Rend and Thunder Clap "Now gains significant damage scaling from Attack Power"). The line had no source in the ledger.
- **Still unsettled:** Earthbound tier (conquestcapped, Kami Labs and Warcraft Tavern give no tier; the 5-second root is on conquestcapped only), Priest/Rogue tournament records (one source). The rest of the due list is countdown-only deep dives that no longer post.
- **No new lines:** the Nov 25 post was mined yesterday and nothing new came out on Thanksgiving.
- **Base branch:** stacked on facts/2026-11-26 (1.12.18, unshipped), which stacks on facts/2026-11-24 and facts/2026-11-23.

## 1.12.18 (2026-11-26)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - November 25, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040), matched section by section by bluetracker.gg (eu topic 639885) and wow.gg (guides/wow-forever-hotfixes-25-11-26). No Nov 24 post. Nothing in the bot contradicted it (checked Alterac Valley, Balance talents, poisons, Journeyman Riding, Dreadsteed, Weaponmaster, Maelstrom Weapon, Hurricane, hawks, Kirin Tor, Revelation, Reinforce, The Quick and the Dead lines).
- **New lines (Nov 25 post):** pvp tip (Alterac Valley objectives now give more reputation and a bit more Honor; the general kill gives much less), travel tip (Dreadsteed of Xoroth and Forsaken Paladin Justice and Retribution grant Journeyman Riding; earlier finishers get it free from Zevrost or Danitha Morr), did-you-knows: Alterac Valley commander buff stacks and 20-minute long-match bonus; Balance changes (Dreamstate replaces Moonfury, Moonkin Form +10% Arcane/Nature, Improved Starfire now 2 points with talent resets); Rogue poisons and Blinding Powder temporarily bind-on-pickup (expires Dec 3 for a recheck).
- **Not added:** Hunter/Warlock pet crit fixes, Hawk behaviour fixes, Paladin Judgement/Exorcism fixes, item and quest fixes, Kirin Tor/Wildhammer war lock, Revelation enchant, Legacy credit fixes (narrow or obvious to veterans).
- **Item Restoration tip kept** (expiry Nov 26 → Dec 3): the Nov 25 article still has only the Nov 11 "disabled" bullet.
- **Warlock mount (correction, 6 lines):** "free mount at 40 from Strahad Farsan in Ratchet" → "free level-40 Summon Felsteed class quest", NPC dropped. Only Classic-era data names Strahad for the Felsteed; conquestcapped's Forever table says the quest starts at your capital city trainer, Icy Veins' Forever page puts Strahad only at the level-30 Felhunter quest, and U4N confirms the free quest without an NPC.
- **Re-verified** 1 more of the 15 "due" lines in part: Thunder Clap works in Defensive Stance (Gfinity, Icy Veins Forever Protection guide); the Attack Power scaling half still has only Gfinity, left as is. The rest are countdown-only deep dives that no longer post, plus Priest/Rogue tournament records and Earthbound tier, still without a second source.
- **Base branch:** stacked on facts/2026-11-24 (1.12.17, unshipped), which stacks on facts/2026-11-23 (1.12.16). No Nov 25 (Wednesday deep) branch was pushed, so the deep pass didn't happen this week.

## 1.12.17 (2026-11-24)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - November 23, 2026" (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040, post #15, Kaivax), matched bullet for bullet by Wowhead (wowhead.com/forever/news/class-and-profession-bug-fixes-wow-forever-hotfixes-for-november-23-2026-383972). Nothing in the bot contradicted it (checked world buffs, Well Fed, clam food, Mortal Strike, Feralheart, Fengus, Darkmoon, Uldaman, Intensity, Chastise lines).
- **New lines (post #15):** professions tip (clam dishes give their proper Well Fed buff again), did-you-knows: world buffs survive zone changes but still drop on raid entry; Fengus' Ferocity and Darkmoon Faire buffs were giving double power until Nov 23; Feralheart 4-piece grants 4 Energy every second for 5 seconds.
- **Not added:** Mortal Strike needs the talent (obvious to veterans), Wisp Form on living players, Filcher's Cowl level requirement, Uldaman Obsidian Sentinel loot, Engineering/Leatherworking recipe and Wetlands/Riverglades quest fixes (too narrow).
- **Item Restoration tip kept** (expires Nov 26): Blizzard's article still has only the Nov 11 "disabled" bullet.
- **Re-verified** 0 of the 15 "due" lines. Warlock mount NPC still unsettled: Icy Veins' Forever Warlock quest page ends at the level-30 Felhunter quest (Strahad Farsan, Ratchet) and has no level-40 Felsteed entry. The rest are countdown-only deep dives that no longer post, plus Priest/Rogue tournament records, Earthbound tier and Thunder Clap/Rend, still without a second source.
- **Base branch:** stacked on facts/2026-11-23 (1.12.16, unshipped).

## 1.12.16 (2026-11-23)
Rolling facts check. No new Blizzard hotfix post since the last run: the Forever hotfix thread (us.forums.blizzard.com/en/wow/t/2403040) still ends at post #14 (Nov 20 hotfixes, Kaivax, Nov 21 00:18 UTC) as far as could be read (post #15 wouldn't open in this unattended run), and Blue Tracker lists no newer Forever blue post. One unannounced hotfix, reported by two independent sources.
- **New line:** did-you-know (since Nov 22, lockboxes, junkboxes and sacks of gems put their contents straight into your bags, so you can't peek inside first). Sources: Wowhead (wowhead.com/forever/news/players-can-no-longer-peek-inside-lockboxes-due-to-reroll-exploit-383956) and foreverchanges.pro/patch-notes (first seen Nov 22 18:03 UTC). Blizzard hasn't posted notes for it.
- **Not added:** Gustberry Juice vendor price 25 copper → 1 silver 25 copper (Nov 21, foreverchanges.pro only, and not worth a line).
- **Re-verified** 1 of the 15 "due" lines: "Invite your friends before you leave the starting area → groups land on the same layer" (Icy Veins layering article; you get a "refresh now" pop-up before moving, matching mein-mmo). The Warlock mount NPC is still unsettled: U4N (updated Nov 23) confirms a free level-40 Summon Felsteed quest but names no NPC, and conquestcapped's table says "your capital city trainer". The other due lines are countdown-only deep dives (days 0 and 1) that no longer post, plus the Priest/Rogue tournament records and Earthbound tier, still without a second source.
- **Base branch:** built on main. The older unmerged branches facts/2026-10-28, facts/2026-10-30b and facts/2026-11-01 (1.6.2, 1.9.2, 1.11.2) are pre-launch and long superseded by main, so they were not stacked.

## 1.12.15 (2026-11-21)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - November 20, 2026" (us.forums.blizzard.com/en/wow/t/2403040, post #14, Nov 21 00:28 UTC; also news.blizzard.com/en-us/article/24315281). Blizzard's pages couldn't be opened in this unattended run; the list was read from patchbot.io (articles/2326) and cross-checked against mmo-champion.com (content/14711), which match. Nothing in the bot contradicted it (checked dungeon resets, Blade Flurry/Shank, Demonic Aegis, Stormshroud, Toron Rockhoof, group finder lines).
- **New lines (post #14):** leveling tip (each dungeon can be reset and entered 5 times an hour, was 10), professions tip (Toron Rockhoof's forge and anvil in Summit of Eternity work for Blacksmithing and smelting), did-you-knows (Stormshroud Armor 3-piece: 3% for 18 energy, was 4% for 30; Blade Flurry now makes Shank hit an extra target).
- **Item Restoration tip kept** (expires Nov 26): post #14 doesn't re-enable it. Ruzzgot's Shipment / "The Big Payback" still not on any Blizzard post; not added.
- **Not re-verified.** 10 of the 15 "due" lines are countdown-only deep dives (days 0 and 1 before launch) that no longer post; the other 5 (Priest/Rogue tournament records, Earthbound tier, Warlock mount NPC, Thunder Clap/Rend) still lack a fetchable second source.

## 1.12.14 (2026-11-20)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - November 19, 2026" (us.forums.blizzard.com/en/wow/t/2403040, post #13, Kaivax, Nov 20 04:00 UTC; also news.blizzard.com/en-us/article/24315281). Nothing in the bot contradicted it (checked Seed Hybridizer, Cultivation, Genn Fairweather / Honored discount, Retribution, Shaper's Terrace, Motes of Unstable Magic lines).
- **New lines (post #13):** camping tip (Seed Hybridizer re-enabled; Scarce Herb Seeds can't go in, combining can fail), travel tip (Horde Skyborne now get the Honored 10% discount on Apprentice and Journeyman Riding from Genn Fairweather), did-you-knows (Retribution Two-Handed Weapon Specialization now boosts all Holy damage with a two-hander; Motes of Unstable Magic are soulbound).
- **Item Restoration tip kept** (expires Nov 26): post #13 doesn't re-enable it.
- **Still not added (one source only).** The Nov 18 Ruzzgot's Shipment / "The Big Payback" fix still isn't on Blizzard's article or post #13, and no second source turned up.
- **Not re-verified.** Warlock mount from Strahad Farsan: warcraft.wiki.gg confirms he's in Ratchet with a level-40 Summon Felsteed quest, but that's Classic-era data and Icy Veins' Forever Warlock quest page couldn't be fetched; not changed. The other oldest lines (Priest/Rogue tournament records, Earthbound tier, leveling deep-dive tips) still lack a fetchable second source in this unattended run.

## 1.12.13 (2026-11-19)
Rolling facts check. No new Blizzard hotfixes since the Nov 17 post: Blizzard's hotfix article (worldofwarcraft.blizzard.com/en-us/news/24315281) still ends at Nov 17, matching Blue Tracker and PatchBot.
- **Item Restoration tip (kept, expiry Nov 19 → Nov 26).** Blizzard's article has only the Nov 11 "disabled while we investigate" bullet and nothing re-enabling it; Icy Veins agrees. Still true, so it stays another week instead of dropping off.
- **Not added (one source only).** foreverchanges.pro lists a Nov 18 hotfix: Ruzzgot's Shipment for "The Big Payback" now drops for everyone in the party with the quest. It isn't on Blizzard's article and the forum thread couldn't be opened in this run. Revisit tomorrow.
- **Not re-verified today.** The Blizzard forums and Warcraft Tavern couldn't be fetched in this unattended run; the 15 oldest lines (Priest/Rogue tournament records, Earthbound tier, Warlock mount NPC, leveling deep-dive tips) are left for the next run.

## 1.12.12 (2026-11-18)
Wednesday deep facts check. New Blizzard posts since the last run: "WoW: Forever Hotfixes - November 17, 2026" (us.forums.blizzard.com/en/wow/t/2403040, post #12, Kaivax, Nov 18 03:24 UTC; also news.blizzard.com/en-us/article/24315281) and "Actions For Blackmaw Hold Abuse - 17 November" (Kaivax, eu.forums.blizzard.com/en/wow/t/643759, confirmed by Warcraft Tavern). Nothing in the bot contradicted them (checked UBRS, Cozy Sleeping Bag, Warsong Gulch, Alterac Valley, Blackmaw Hold, Flurry/Windfury lines).
- **New lines (post #12 and the Blackmaw post):** leveling tip (Upper Blackrock Spire back to intended health and damage, needs a full group), camping tip (Cozy Sleeping Bag Resting aura, no sleeping while mounted), did-you-knows: Soulforge Armor Spell Power instead of Strength for Paladin tanks, the Blackmaw Hold loot bug and Blizzard's gold removal and suspensions, Alterac Valley quests at 58 and no mounting in Warsong Gulch starting rooms.
- **Leatherworking Camp Tent (correction, 7 lines).** "1-hour rested-XP buff that survives death" → adds rested XP worth 5% of a level for you and anyone sitting nearby, on the shared 1-hour camping cooldown (Blizzard's camping article, news.blizzard.com 24301516; wow-professions.com). No source says anything survives death.
- **Hyjal legendary (correction, 6 lines).** "Hyjal Summit drops Forever's first legendary weapon" isn't in any Blizzard post; Kami Labs lists how Taldramir is obtained as unknown. Removed the claim, retired the "Chase the Hyjal Summit legendary" tip and the matching did-you-know; the raids deep dive now says Blizzard hasn't said where Taldramir comes from.
- **Camping unlock (correction).** "The Great Outdoors unlocks campfires" → the Basic Campfire comes with Cooking at skill 1 and the quest introduces camping (Blizzard 24301516, wow-professions.com). Cooking tip "90, then 200" → "90, then 220" (Expert kit learned at 200, placed at 220; wow-professions.com, rankedboost, warcraft.wiki.gg).
- **Warrior card (correction).** Crits give 100% more Rage, not 75% (Blizzard beta post eu.forums.blizzard.com/en/wow/t/633050, Warcraft Tavern).
- **Deep pass.** The Nov 16 class changes (Druid, Priest, Rogue, Shaman, Warrior) are all bug fixes apart from Vampiric Embrace (already in the bot); no class card, keybind layout or rotation needed a change. Raids: Dec 9 still matches; Blizzard still hasn't given an unlock hour.
- **Vampiric Embrace did-you-know** reworded shorter ("From the Nov 17 maintenance … 10% of the Priest's Shadow damage, not 20%"), same facts; keeps `test_detail_levels` passing on Nov 23.
- **Re-verified** 11 of the 40 oldest lines unchanged (Spearing Strike, riding costs, Honored discount, camp buffs vs class buffs, Legacy Points, Warlock/Mage/Shaman tournament records, city guards, Well Fed) plus the corrections above.
- **Not verified, needs a look.** "Invite your friends → groups land on the same layer": mein-mmo says you have to accept a prompt to move to your leader's layer (one source, not changed). Priest 9–12 and Rogue 5–11 tournament records, Thunder Clap/Rend, the Warlock mount NPC, the starter profession quest and "only Shamans and Druids have travel forms before 40" still have only one source. Earthbound tier still unsettled.

## 1.12.11 (2026-11-17)
Rolling facts check. New Blizzard post since the last run: "WoW: Forever Hotfixes - November 16, 2026" (us.forums.blizzard.com/en/wow/t/2403040, post #11, Kaivax, Nov 17 02:17 UTC; also news.blizzard.com/en-us/article/24315281). Nothing in the bot contradicted it (checked Fishing Rack, Vampiric Embrace, Windfury Totem, Maelstrom Weapon, Drowned City, Enchant Boots lines).
- **New lines (post #11):** camping tip (Fishing Rack gives lures to everyone, Bloated Fish drop more often), did-you-know (Vampiric Embrace party healing 20% → 10% of Shadow damage with the Nov 17 maintenance, the Priest's own healing doubled so solo is unchanged), did-you-know (reputation Formula: Enchant Boots - Speed is now bind-on-pickup).
- **Retired** the Auction House 1-copper deposit did-you-know (expired Nov 17). No source yet confirms it went live, so no "since Nov 17" replacement.
- **Not re-verified today.** Blizzard's class deep dives and development notes couldn't be fetched in this unattended run; the 15 oldest lines (Warrior/Shaman/Warlock card lines, Priest/Rogue tournament records, leveling deep-dive tips) are left for the next run.

## 1.12.10 (2026-11-16)
Rolling facts check. Only new Blizzard post since the last run: "Player-Level Dungeon XP Adjustment - November 14" (Kaivax, us.forums.blizzard.com/en/wow/t/2416343, live about 01:15 UTC Nov 15), confirmed by Icy Veins (icy-veins.com/wow-forever/news/level-difference-needed-to-remove-enemy-xp-in-dungeons-increased) and foreverchanges.pro. Blizzard's hotfix article (worldofwarcraft.blizzard.com/en-us/news/24315281) has nothing newer than Nov 13.
- **Dungeon XP tip (correction).** "since Nov 13, if a mob is trivial (gray) for anyone in the party, nobody gets kill XP" → "since Nov 14, if anyone in the party is more than 12 levels above a mob, nobody gets kill XP for it".
- **Channeler's Ring swap.** Added "until raids open on Dec 9" (Blizzard's Nov 13 developer note), expires Dec 9.
- **New lines (Nov 13 hotfixes, news 24315281):** leveling tip (Drowned City trash respawn 1 → 2 hours), basics tip (second-spec action bars no longer reset on logout), did-you-know (Wild Growth healing coefficient 3.3% → 6.6%).
- **Retired** the "class balance changes on Tuesdays / first round Nov 10" did-you-know (expired Nov 16). No second tuning round has been announced.
- **Re-verified** 11 of the 15 oldest lines (Warrior and Warlock cards, Shaman and Warlock tournament records) against Blizzard's Warrior & Paladin deep dive (news.blizzard.com 24301514), Rogue & Warlock deep dive (24310968), Kami Labs and timesaver.gg.
- **Still not verified.** Priest 9–12 and Rogue 5–11 tournament records (one source only, timesaver.gg); Warlock mount from Strahad Farsan in Ratchet (one full source, conquestcapped.com); Earthbound tier (bot says 16, Blizzard's last official placement is 21; GuildOrder shows 16 but looks outdated). Not changed.

## 1.12.9 (2026-11-14)
Rolling facts check against Blizzard's Nov 13 hotfixes (us.forums.blizzard.com/en/wow/t/2403040, post #10, Kaivax, Nov 14 01:54 UTC; full list also on wow.gg/guides/wow-forever-hotfixes-13-11-26).
- **Paladin Judgement (correction).** "Since Nov 11, Paladin Judgement counts as a ranged attack" → Judgements are ranged since Nov 11, except Judgement of Command, which since Nov 13 counts as melee and triggers on-hit effects.
- **Warrior keybinds.** Berserker Rage note "breaks fear" → "breaks fear and Sap" (Nov 13: Berserker Rage now correctly removes Sap).
- **New lines (post #10):** leveling tip (no kill XP for anyone if a mob is trivial for any party member), did-you-knows: stun diminishing returns between players and creatures, Windfury Totem procs from non-main-hand melee abilities (not Whirlwind/Mutilate off-hand strikes), Berserker Rage removes Sap, Channeler's Ring now spell power and the one-way Blessed Band of Light swap at Pix Xizzix.
- **Re-verified** 10 of the 15 oldest lines (Shaman and Warlock cards) against Blizzard's Mage & Shaman deep dive (news.blizzard.com 24302097), the Nov 2 development notes (us.forums.blizzard.com/en/wow/t/2360696/9) and the Rogue & Warlock deep dive as reproduced by Warcraft Tavern, plus Kami Labs.
- **Not verified, needs a look.** Earthbound tier: the bot says Earthbound (Elemental, 16) and Call of Thunder (21); Blizzard's Oct 7 deep dive had Call of Thunder at 16 and Earthbound at 21, and the Nov 2 notes moved talents without mentioning either. Not changed until a post-launch source settles it. Also unverified: Warlock mount from Strahad Farsan at 40, and the Priest/Rogue/Shaman tournament records.

## 1.12.8 (2026-11-13)
Rolling facts check against Blizzard's Nov 12 post (us.forums.blizzard.com/en/wow/t/2403040, post #9, Kaivax): "due to an unexpected delay in deployment", the Enhancement Shaman changes listed with the Nov 10 hotfixes went live on Nov 12, 10:45 a.m. PST.
- **Windfury tip (correction).** "since Nov 10 a weapon imbue and a weapon totem work together" → "since Nov 12".
- **Class tuning did-you-know (correction).** Said the Nov 10 round reworked Enhancement's Maelstrom Weapon → now says the Enhancement changes slipped to Nov 12. Still expires Nov 16.
- **Auction House deposit.** "with the Nov 17 maintenance" → "with the weekly maintenance on Nov 17 (Nov 18 in Europe)", per the EU copy of post #6 (eu.forums.blizzard.com/en/wow/t/639885). Still expires Nov 17.
- **New lines (post #9):** Shaman leveling tip (all 5 points in Maelstrom Weapon: 6–10 procs a minute by rank, 20% cast time and mana per stack at every rank; was 20 a minute and 4–20% by rank), did-you-know (Mental Dexterity 33/66/100% of Intellect as Attack Power, was 50/100/150%). The Enhancement rotation's "instant Lightning Bolt when Maelstrom Weapon is full" still holds (5 × 20%).
- **Not re-verified today.** The 15 oldest lines (Priest/Rogue tournament records, Shaman and Warlock card lines) couldn't be checked: Blizzard's class deep dive and development notes didn't load in this unattended run. Left for the next run.

## 1.12.7 (2026-11-12)
Rolling facts check against Blizzard's Nov 11 hotfixes (us.forums.blizzard.com/en/wow/t/2403040, posts #7 and #8, Kaivax, Nov 12).
- **Auction House deposit (correction).** Post #7: the Auction House changes were pulled from the Nov 10 update and go live with the Nov 17 weekly maintenance. The 1.12.6 did-you-know "minimum deposit is 1 copper since Nov 10" → "drops from 1 silver to 1 copper with the Nov 17 maintenance", expires Nov 17. Removed from the 1.12.6 release note.
- **New lines (post #8, Nov 11 hotfixes):** Tailoring tip (Woolen bags, Green Silk Pack and Red Mageweave Bag now 5 bolts, Black Silk Pack 6), gold tip (Item Restoration switched off while Blizzard fixes a critical bug, expires Nov 19), did-you-know (Paladin Judgement is a ranged attack: ranged hit, no melee procs), did-you-know (Riverglades Twilight Forgemaster's Mark of Flames +1,000 → +50, Twilight Enforcer's Smash reduced).
- **Re-verified** 13 of the 15 oldest lines (Rogue and Shaman cards) against Blizzard's Mage & Shaman deep dive (worldofwarcraft.blizzard.com/news/24302097) and the Rogue & Warlock deep dive as reproduced by Warcraft Tavern. Not verified: "Priests went 9–12" and "Rogues went 5–11" in the beta tournament finals; Kami Labs' finals breakdown has no Priest or Rogue record. Left for the next run.

## 1.12.6 (2026-11-11)
Wednesday deep facts check against Blizzard's Nov 10 hotfixes (news.blizzard.com/en-us/article/24315281; us.forums.blizzard.com/en/wow/t/2403040, post #6), the first class tuning pass.
- **Enhancement.** Stormstrike went from a 6 to an 8-second cooldown (and 150% to 100% weapon damage): the Enhancement rotation said "every 6 seconds", now "every 8 seconds". New Shaman tip: weapon imbues and weapon totems now work together (Windfury Weapon + Windfury Totem). The "keep Strength gear" tip stays.
- **Warlock.** Card: Imp, Voidwalker, Succubus and Incubus got about 15% more base health on Nov 10 (added to the pets line). Affliction rotation: Wrack is now a 6s channel that makes your DoTs tick 100% faster, so "Wrack at 31" → "Wrack at 31 with your DoTs up". New tip: Soul Siphon now scales with Corruption, Siphon Life and Bane of Agony on the target (up to 36%).
- **Tuning did-you-know.** Was "the first round, Nov 10, covers Hunter and Warlock pets, Affliction and Enhancement" (written before the numbers) → now says what landed. Still expires Nov 16.
- **Camping deep dive.** Journeyman Campfire: Cooking 140 → 90 (Nov 10 hotfix). Expert stays 220 (Warcraft Tavern, wow-professions.com). Note: five other camping lines say a campfire "holds 10 at Cooking 200"; 200 looks like where you learn the Expert kit and 220 where you can place it. Not changed today, needs a Blizzard source.
- **Paladin (correction).** "Seal twisting now comes from the Ret talent Twist of Light" was wrong since the Nov 2 development notes: Twist of Light was removed and Unsealed Wrath is the 31-point Retribution talent (Wowhead's write-up of the dev notes, Kami Labs). Card line and talent list updated.
- **New lines (Nov 10 hotfixes):** gold tip (most quests from 48 pay gold, no XP-to-gold at 60), Blacksmithing tip (Coarse Grinding Stone skill-ups to 90), did-you-know (AH minimum deposit 1 copper, was 1 silver).
- **Raid check.** Dec 9 for all three raids still matches; Blizzard still hasn't given an unlock hour. No raid lines changed.
- **Re-verified** 39 of the 40 oldest lines (Druid, Hunter, Mage, Paladin, Priest cards) against Blizzard's class deep dives, the Nov 2 development notes and tournament results; the 40th (Twist of Light) is the correction above.

## 1.12.5 (2026-11-10)
Rolling facts check against Blizzard's Nov 9 hotfixes and the Nov 10 PvP faction balance post.
- **Faction balance (Blizzard, Nov 10, us.forums.blizzard.com/en/wow/t/2408781).** Character creation now reacts to each region's overall PvP split instead of point-in-time counts, and it will get increasingly hard to make Horde on NA PvP. Rulesets deep dive tip was "try again later, Blizzard recalculates through the day" → now "plan for it to stay hard for a while". New did-you-know: ~55/45 split in the most lopsided region, goal 50/50. `test_new_facts_present` guards the new wording.
- **Nov 9 hotfixes (us.forums.blizzard.com/en/wow/t/2403040, post #5).** New PvP tip: Nifty Stopwatch no longer shares a cooldown with Sprint, Dash or Blink. New Warlock tip: finished "Summon Felsteed" before the fix → summon it once for the riding skill (expires Dec 9). New did-you-know: player cap lowered in congested zones, more on PvP.
- **Enhancement (Blizzard, "Class Tuning Incoming - November 10", t/2404092).** New Shaman leveling tip: collect Strength and Attack Power gear; Blizzard is making Strength Enhancement's best stat. The Nov 10 tuning has no numbers yet; the existing "Tuesday tuning" line stays (expires Nov 16).
- **Raid countdown check.** Dec 9 for all three raids still matches every source; Blizzard still hasn't given an unlock hour. The Dec 9 callout said "Raids are open" in the noon post and the evening check-in title said "Raids are open", which may be before unlock: now "Raid day … all open today" and "Raid day". Countdown titles on Dec 7–10 checked with the preview (2 days, 1 day, Raids open today, Day 37 + Next up: Hardcore). New test guards it.
- **Re-verified** 13 of the 15 oldest Druid and Hunter class-card lines against Blizzard's Hunter and Druid class deep dive (news.blizzard.com 24301515). Not verified: the Tauren War Stomp 90-second cooldown and the Druid tournament record; no source found today, left for the next run.

## 1.12.4 (2026-11-09)
Rolling facts check, and the Nov 8 refusal loop. 6 new tests.
- **Discord refusals (20062) aren't retried every minute.** Nov 8: one server's noon post got 403/20062 every minute for the 3-hour window (180 ERRORs with tracebacks), then `slot_missed` said the bot was offline. Now the first refusal marks the slot `refused`, logs `post_refused` once (ERROR once a week per channel, INFO after, no traceback), tells staging once, and `slot_missed` says `reason=refused`. `/postnow` still tries. The same day a setup reminder got 20062 *without* the button, so 1.12.3's button theory doesn't cover it; the fallback stays, the docstring says so. `postnow_outcome` reports `refused`.
- **Facts ledger.** `forever_bot/facts_ledger.json`: one entry per tip, fact, deep-dive line, pro tip and class-card line (468), with source, `added`, `verified` and optional `expires`. `tools/facts.py` keeps it in step (`sync`, `due`, `dupes`, `verified`, `record`, `expiring`, `check`); `test_ledger_matches_pools` fails if a line is added or removed without it.
- **Fresh first, no repeats.** `pick()` gives each line added in the last 14 days one day up front (lines from the same batch go one a day, the day after they're added), only for the main post's picks so the evening check-in doesn't repeat it. Lines past `expires` drop out of rotation by themselves.
- **🔧 Hotfix line.** Hotfix, tuning, patch-note and known-issues headlines sort to the top of the news embed with a 🔧.
- **Facts (checked against Blizzard's Nov 5, Nov 6 and Nov 8 posts).** Dungeon kill XP +50% (Nov 8): leveling deep dive, dungeon pro tip, a new leveling tip. PvP faction lock happened on launch night: ruleset deep dive and tip now say so (was "may"). Voidwalker +~40 base health on the Warlock card. New tips: Tanning Rack at 125 (was 140), Tauren Plainsrunning no longer stacks in BG prep and drops when carrying a flag, level-40 gold for mount + dual spec. New did-you-knows: Taldramir (plus a ⛏️ datamined line on its questline), dual spec at 40, the dungeon XP change, Tuesday class tuning (expires Nov 16). Pre-launch raid lines now include Onyxia's Lair.

## 1.12.3 (2026-11-06)
From the Nov 3–6 live logs (82 servers). 3 new tests; `test_status_watcher` no longer depends on the date.
- **Blocked retries aren't "late".** "Forever and ever.", EREBOR and Salt Raptors have channels the bot can't post in. The scheduler retries each minute, and at 5 minutes it logged `slot_late` "bot restarted or was down at post time" every day, though the bot was up. `slot_late` now skips slots already marked `blocked`; `post_blocked` and `slot_missed reason=blocked` still report them.
- **Welcome / setup reminder fallback.** Nov 6 Eternal Wardens: Discord refused the message with the 📍 Post here button (403, code 20062 "requires an application to be authorized by the user"), so neither the welcome nor the reminder landed. New `send_with_setup_button()` resends the same embed without the button on 20062 (`setup_button_refused`, INFO); the embed already says to run `/setup`. Other errors still fail as before. `welcome_sent` and `setup_reminder_sent` log `button=`.
- **Health count.** `refresh_done` no longer counts sources that are switched off or not configured (YouTube, off since 1.1.1), so a healthy run reads `ok=4 total=4` instead of `ok=4 total=5`. New `off=` field lists them. The `/status`-style health line in posts already left them out.
- **Test fix.** `test_status_watcher`'s fake Bluesky post was dated Nov 4 while `status.check()` uses the real clock; from Nov 5 it was outside the 2-hour first-run window and the test failed. The post is now dated from the current time.

## 1.12.2 (2026-11-03)
Hardening from a week of live error/warning logs (Oct 28 – Nov 3). 18 new tests; the two tests that were already failing on main are fixed.
- **Roll call (Nov 2, Runedone).** A Warrior click arrived after Discord's 3-second window (10062 "Unknown interaction"); the board edit failed, then the "Saved as" fallback failed the same way and dumped a traceback. Now the pick is saved first, Discord is answered (board edit, or `defer` off-board) before the class tips card is built, and an expired interaction gets no second reply (`rollcall_late`, WARNING, `saved=True`). Storage errors reply "Couldn't save that" instead of throwing; a broken tips card can't undo a saved pick.
- **Server removed mid-pass (Nov 3, WoWffles).** A schedule pass over ~50 servers takes ~25s. WoWffles removed the bot mid-pass; its config and "posted" marks were deleted, but the pass still held the old config and logged a false `slot_missed reason=offline`. New `live_cfg()` re-reads each server right before ticking it (also picks up `/frequency` changes made mid-pass), and skips servers the bot can't see (`tick_skipped`, once). Used by the daily scheduler, launch-night posts, event posts and status alerts. `on_ready` logs `stale_configs` for servers that removed the bot while it was offline (data kept).
- **Schedule changes.** `/frequency` and re-running `/setup` now call `skip_passed_slots(..., before=old_cfg)`: only slots whose time or time zone changed and are already in the past are skipped, so the reply ("passed slots wait for tomorrow") is true, with no late backfill and no false `slot_missed`. Unchanged slots that are due right now still post.
- **Missed slots are reported once.** The dedupe was in memory, so The NeverEnding Story's Nov 1 noon slot was logged three times across deploys. Now stored as a `missed` mark.
- **Blocked channels log less.** "Forever and ever." has been blocked since Nov 1 and logged an ERROR for every slot and event, every day. New `blocked_level()`: ERROR the first time per channel per week (the week admins get the notice), INFO after (`repeat=true`). Applies to `post_blocked`, `event_blocked`, `milestone_blocked`.
- **Exceptions.** All buttons and dropdowns (views and dynamic items) share one `on_error`: one `component_error` line, a private "try again", and nothing at all for expired interactions (`component_late`). `on_app_error` returns quietly for expired interactions (`command_late`). `on_command_error` ignores `CommandNotFound` (Nov 1 "Ignoring exception in command None" was someone @mentioning the bot). New `on_error` for gateway events. A log filter turns discord.py's own 10062/40060 tracebacks (Oct 30 "Ignoring exception in autocomplete for 'setup'") into one WARNING line; real bugs keep their traceback. `/whatdoesthatmean` autocomplete can't throw.
- **Loops.** Launch-night and event posts isolate each server (`milestone_crashed`, `event_crashed`) so one bad server can't stop the rest. The status check survives a source timing out (Bluesky, Nov 2) with a 60s session timeout and `status_check_failed`. The heartbeat, which restarts the other loops, can no longer crash itself (`heartbeat_crashed`).
- **Tests already failing on main.** `test_release_notes_and_update_line` checks the newest release that has a line, not 1.11.0's `/datamined` wording. `test_content_corrections` allows "Lava Burst was cut…" while still blocking Lava Burst listed as an ability, keybind or rotation step. The 1.11.0 release note no longer says Ice Lance does 200% more.

## 1.12.1 (2026-11-03)
Facts check against Blizzard's WoW Forever development notes (updated Nov 2, launch tuning).
- **Shaman:** Lava Burst removed, Call of Thunder (+5% Lightning Bolt / Chain Lightning crit) in its slot; Elemental Mastery renamed Lightning Mastery; Totemic Projection renamed Totemic Call (pulls totems to you, 30s cooldown); Riptide 12s cooldown, HoT only; Stormstrike 6s cooldown. Class card, talents, `/keybinds` layout (4 = Lightning Shield, C = Totemic Call), Elemental and Enhancement rotations, one fact.
- **Mage:** Ice Lance back to 300% vs Frozen, 8s cooldown shared with Fire Blast (class card, rotation). Ice Lance / Frost Blast fact is now Blizzard-confirmed, no longer datamined.
- **Hunter:** all traps share one 30s cooldown (was "Frost and Fire separate").
- **Paladin:** Salvation and Mass Salvation removed. Righteous Fury at 10 is now Blizzard-confirmed, no longer datamined.
- **Priest:** Holy Binding replaces Binding Heal (talents); Shadow Word: Death self-damage 30% (was 10%).
- **Warlock:** pet health 2 per Stamina (was 7.5): class card and tournament deep dive. Drain Soul's damage-tick shard chance cut a lot: leveling tips now say to finish the kill with it.
- **Druid:** Lacerate is a Feral talent (bear rotation).
- `test_content_corrections` no longer forbids "300% more" (Blizzard reverted to it) and guards the new facts instead.

## 1.12.0 (2026-11-02)
Launch prep, and Forever Sherpa no longer ends on Dec 9.
- **Launch-night posts without pings.** New `LAUNCH_POST_MINUTES = (60, 0)`: a plain post an hour before launch and one at go time, in every countdown channel. `NOTIFY` still controls pings (and brings back T-10 when on). Go-time post points new players to `/tips topic:basics` and `/draggedalong`; Alliance servers get "For the Alliance." `milestone_sent` logs `guild_name` and `ping`.
- **No end date.** `phase()` returns `("live", day_number)` after raids instead of `("done", None)`: titles read "Day N of WoW: Forever", topics rotate through `LIVE_TOPICS` (post-launch topics + raids). A "Next up" line comes from the new `NEXT_UP` list, each entry with a show-until date so posts never point at something stale. Dec 10 callout tells servers the posts keep going.
- **Raid day.** New `raids` deep dive ("Raid night") is Dec 9's topic. Topics without a tip bank take their pro tip from the deep dive, and the highlight never repeats the pro tip.
- **Onyxia everywhere.** Raid headers, check-ins and `/countdown` use `RAIDS_SHORT` (Barrow Deeps, Hyjal Summit and Onyxia's Lair). On Nov 2 the countdown header still listed only two raids.
- **Blocked channels.** On Nov 2 two servers' 7 PM posts were blocked by channel permissions and the log blamed the bot being offline. Now: a once-a-week notice in the server's system channel (or first postable channel) with the fix (`blocked_notice_sent`); `slot_missed` has `reason=blocked|offline`; the staging warning goes out once per slot, not every minute of the 3-hour retry window.
- **Setup reminder.** On Nov 2, 8 servers added the bot; Orbitrap (35 members) and GIGACHADDERS never set it up. Servers still not set up 4 hours after joining get one follow-up in the welcome channel (launch countdown + 📍 Post here, no pings). Once per server, only within 7 days of joining, checked by the 30-minute heartbeat. Log events `setup_reminder_sent`, `setup_reminder_no_channel`, `setup_reminder_failed`.
- **Status alerts:** still watch-only. New `status_near_miss` logs WoW posts from Blizzard Support that the matcher skipped, so the wording can be checked on launch night.
- Help and README wording no longer say the bot stops after Dec 9.

## 1.11.1 (2026-10-31)
From live logs. `parse_hhmm` reads `13pm`–`23pm` as 24-hour times (Equinox typed "16pm, 22pm", got rejected and left). `/postnow` re-sends slot 0 when it was only marked done by `skip_passed_slots` (new `skipped` marker) or was sent to a channel the server has moved away from (new `dailychan` records via `Store.posted_channels`); Primeval moved channels after setup and got "already up" three times. Posts sent before 1.11.1 have no channel record and are treated as posted here. `/frequency times:3` maps to the 3-a-day preset.

## 1.11.0 (2026-10-31)
Content pass. Every tip topic has 15+ tips (was 5–11); did-you-know grows from 47 to 120. New `content.dm()` marks datamined or beta-client items: shown with a ⛏️ label, filtered per server via the new `datamined` guild column and `/datamined` command (default on). `render.V()` applies the filter everywhere tips, facts and deep dives are picked; `render.datamined()` scopes it per render. `/tips` Standard now shows 8 tips (Brief 3, Detailed all). Plus One gets `PLUS_FACTS` and a 🎲 hub button. Corrections: Merchant Coast is in the Barrens; Ice Lance +200% vs frozen; Lava Burst 21 / Elemental Mastery 31 / Earthbound 16; Arcane Wrath replaces Missile Barrage at 16; Onyxia's Lair (40) added to Dec 9.

## 1.10.8 (2026-10-31)
Glossary: `bis` (aliases `best in slot`, `bis list`), shown as "BiS". A placeholder that says Forever's lists are coming once there's real data. Someone looked it up on Oct 30 and got "not in my book".

## 1.10.7 (2026-10-30)
Time zone autocomplete can't crash: `resolve_tz` treats a tzdata folder name (`America`) as not-a-zone instead of raising `IsADirectoryError`, and `_tz_ac` falls back to the popular list on any error (logged as `tz_autocomplete_failed`). `American/...` is read as `America/...`.

## 1.10.6 (2026-10-30)
Leaner owner DMs: member count and the bot's server count only. No server name, ID, channel, post time or time zone. Removals still say how long the bot stayed and whether the server was set up. `owner_setup_text` is folded into `owner_alert_text("setup", ...)`.

## 1.10.5 (2026-10-30)
Owner DM when a server finishes its first setup (`/setup` or the 📍 Post here button): server name and size, channel, post times and time zone. Brings the bot in line with the privacy page's "Server alerts" row. Changing settings later doesn't DM.

## 1.10.4 (2026-10-30)
What's new calls out the bot's new profile photo and banner. No 🆕 line in posts; no behavior changes.

## 1.10.3 (2026-10-30)
Log what `/postnow` did. On Oct 30 two admins ran `/postnow` right after setup and the logs showed no `post_sent` and no reason.
- New log event `postnow` with `outcome=` `posted`, `already_up` (today's full post counts as done and the server is on 1 post a day), `already_posted`, `finished`, `blocked`, `failed`, `error` or `other`, plus `slot` and the start of the reply.

## 1.10.2 (2026-10-30)
Fix owner DMs. In 1.10.0 they failed with `'NoneType' object is not callable` (two joins on Oct 30): the method was named `owner_id`, which discord.py's `Bot` already sets to `None`. Renamed to `alert_owner_id`; a test now runs the DM path on a real `ForeverBot`.

## 1.10.1 (2026-10-30)
Keep behind-the-scenes releases out of What's new.
- Releases marked `"internal": True` in `RELEASE_NOTES` are left out of `/whatsnew` and the What's new page. 1.10.0 (owner alerts) and 1.10.1 are internal.

## 1.10.0 (2026-10-30)
Know right away when servers come and go. Four servers added the bot on Oct 30, and two left within minutes.
- **Owner DMs on join and leave.** The bot DMs its owner when it's added to a server (name, members, new total) and when it's removed (how long it stayed, whether it was ever set up).
- The owner is whoever owns the app in the Discord Developer Portal. `OWNER_ID` overrides it; `OWNER_ALERTS=off` turns the DMs off.
- New log events: `owner_dm_sent`, `owner_dm_failed`.

## 1.9.1 (2026-10-30)
Facts check. No behavior changes.
- **Roleplay-PvP ruleset.** Blizzard added it for launch (Aggrend, Oct 22; ruleset article updated Oct 22). Ruleset lists in the day-9 rundown, the ruleset deep dive and the neutral FAQ now name it. Its faction rules aren't announced, so nothing says it locks a faction.
- **Skyborne Wind Blessed 3% → 2% haste** (Blizzard development notes, Oct 26). Day-5 vets line and Skyborne deep dive.

## 1.9.0 (2026-10-30)
Tell servers what changed, without extra messages.
- **🆕 line in the next post after a release.** Releases with a `line` in `RELEASE_NOTES` add one short line above the post's footer, once per server. Existing servers get the 1.8.1 line (clips and time zones) in their next post. Servers set up from now on start up to date and don't get old news.
- **New `/updates [on]`** (admins): turn those lines off or on. On by default.
- **New `/whatsnew`**: the last three releases in plain words, linking to the full page.
- **What's new page** at foreversherpa.github.io/whatsnew.html, built from the same notes with `python tools/build_whatsnew.py <path>`.
- `RELEASE_NOTES` in `content.py` holds the player-facing notes; a test fails if the newest entry doesn't match `__version__`.
- New log events: `update_line_sent`, `updates_set`.

## 1.8.1 (2026-10-29)
Fewer dead ends. On Oct 29 an admin needed three tries at `/setup` because the time zone had to be exactly `America/Chicago`.
- **Time zones the way people type them.** `/setup timezone:` takes `central`, `CST`, `Central Standard Time`, `america/chicago`, `New York`, `UK`, `CET`, `Helsinki`, `UTC-6` and more. The box suggests matches as you type, and the confirmation says what it read ("Read `central` as America/Chicago").
- **Times the way people type them.** `post_time` and `/frequency times:` also take `noon`, `midnight`, `7p`, `7 p.m.`, `19.30`, `1930` and `19h30`.
- **Clear errors.** A time zone or time that still can't be read is quoted back with suggestions ("Did you mean `America/Chicago`?") and "Nothing was changed."
- **No more bare "Run `/setup` first."** Every admin command used before setup (`/pinpost`, `/frequency`, `/postnow`, `/verbosity`, `/statusalerts`, `/clips`) now explains why and offers the **📍 Post here** button.
- **Tips pass.** Every tip now reads "**do this** → why". Merged duplicates (rested XP, Well Fed, camp buffs, recipe tracking, reagent bags, guard directions), put the strongest tips first (Brief shows 3), labeled the Horde-only racial tips, and made the PvP tips faction-neutral. `/tips` titles get their own icons. No new facts.
- New log events: `input_rejected` (field and what was typed), `needs_setup`.

## 1.8.0 (2026-10-29)
Let servers trim the post. On Oct 28 two servers left within 20 minutes of seeing their first post.
- **New `/clips [on]`** (admins): turn the Twitch clips under each post off or back on. On by default. Applies to full posts, check-ins, `/preview` and `/postnow`. `/status` shows "clips off" when it's off.
- **Welcome card lists the settings that matter.** New servers now see a short "Make it fit your server" list: `/preview`, `/verbosity`, `/clips`, `/frequency`, `/hold` and `/skipnews`, `/statusalerts`.
- New log event: `clips_set`.

## 1.7.1 (2026-10-28)
Gentler first day. On Oct 28 two servers set up after noon and got the noon full post backdated (37 and 146 minutes late, about 2,000 characters plus clips); one left 11 minutes later.
- **No stale catch-up after setup.** Setting up (📍 Post here or a first `/setup`) after today's post time skips the slots that already passed instead of sending them late.
- **Short first look instead.** The channel gets a check-in-sized post right away (countdown, a tip, a class spotlight, a did-you-know; no news or clips) that says when the full daily post starts. Skipped if the next scheduled post is within an hour.
- The late-post warning now says "bot restarted or was down at post time".
- New log events: `setup_skipped_slots`, `first_post_skipped`, `first_post_blocked`, `first_post_failed`; the first look logs as `post_sent type=first`.

## 1.7.0 (2026-10-28)
Make setup obvious. On Oct 28 a new server tried seven commands in 22 minutes, never found `/setup`, and left.
- **Welcome card on join.** The bot posts a short hello in the server's system channel (or the first channel it can post in) with a **📍 Post here** button. One click by someone with Manage Server sets up the daily post in that channel at the default time (noon Central). The button disappears once it's used.
- **Setup reminder.** In a server that isn't set up yet, using a member command adds a private one-liner: admins get the **📍 Post here** button, everyone else is told to ask an admin. At most once every 6 hours per person. Commands-only installs get the invite link instead.
- **`/setup` channel is optional.** Leave it empty to use the channel you're in.
- **`/help` says "⭐ Start here"** at the top of every page until the server is set up, with the **📍 Post here** button for admins.
- New log events: `welcome_sent`, `welcome_no_channel`, `welcome_failed`, `quick_setup`, `setup_nudge`.

## 1.6.1 (2026-10-27)
- **Clips:** never two from the same streamer in one post (Forever clips included), near-duplicate titles are dropped, and clips under 20 views are skipped.
- **Did you know:** 15 new lore and dungeon facts (Varian in Alcaz Prison, Dalaran's dome, Hyjal's old exploits, the Southshore vs Tarren Mill rivalry...). Retired 4 that just repeated tips.
- **No repeats inside a post:** a fact about something the post already covers (same place, or the day's topic) is skipped; a pro tip that repeats the day's 🧙 paragraph is swapped for an on-topic line from that day's deep dive; check-in facts avoid the tip and class spotlight.
- Horde-only Skyborne mount vendor tip is labeled on neutral servers; "Pvp tip" reads "PvP tip".

## 1.6.0 (2026-10-27)
- **WoW: Forever status alerts.** Every 5 minutes the bot reads Blizzard Support's official Bluesky feed and keeps posts about Forever (or Battle.net-wide outages). Problems, maintenance and the follow-up "fixed" posts go to each server's countdown channel; "all good" posts never do. No pings.
- Starts in **watch-only mode** (`STATUS_POST_TO_CHANNELS = False`): it logs `event=status_would_post` so the matching can be checked on real posts first.
- New `/statusalerts [on]` (admins) to turn alerts off or on per server. On by default.

## 1.5.2 (2026-10-27) · hotfix
- Servers that added only Forever Sherpa's commands (not the bot) now get a clear message with the full invite link when they run `/setup`, `/preview`, `/postnow`, `/frequency`, `/verbosity` or `/pinpost`, instead of an error. Two servers hit this on day one.

## 1.5.1 (2026-10-27) · hotfix
- `/setup` (and `/pinpost`) on a channel the bot can't see, usually a private one, now explains how to add Forever Sherpa to that channel instead of "Something went wrong." Two new servers hit this on day one.

## 1.5.0 (2026-10-27)
More depth, from Blizzard's PvP and Legacy posts plus Warcraft Tavern's profession, Legacy and camping guides.
- 40 new tips: leveling +4, PvP +6, camping +5, professions +6, travel +2, and new **gold** (5) and **legacy** (7) topics in `/tips`.
- Two new post-launch topics with deep dives: **The Legacy System** and **Camping 101**. The rotation now covers 7 topics between launch and raids.
- Post-launch posts now include a highlight from the day's deep dive (1 at Standard, 2 at Detailed).
- 9 new did-you-knows (Legacy, PvP ranks, recipes, camping, Shaman PvP sets).
- Fixed: daily rotation got stuck on one item when a list had exactly 7 (or 14, 21...) entries.
- New `/dungeons`: Forever's nine new dungeons with level ranges, locations and how to get in (Blizzard's preview).
- New `/addons`: starter picks that work on Forever, install steps, and what to skip (WeakAuras, Classic versions, combat-log addons).
- Alliance support on class cards: Alliance race lists (Dwarf Shaman, Human Hunter, Gnome Priest, Alliance Skyborne Mage are new) and Alliance racial PvP tips. Neutral servers see both race lists.
- Fixed: Plus One quiz called Shaman "Horde-only"; Dwarves can be Shamans on Alliance in Forever.
## 1.4.3 (2026-10-27) · hotfix
- New `/rollcall`: who's playing what in this server, grouped by class (names shown, nobody pinged). Private by default; `share:True` posts it in the channel.

## 1.4.2 (2026-10-27)
- Faction-neutral by default. Posts, More detail, `/tips` and `/faq` no longer assume Horde unless the server picks Horde in `/setup`. Labeled Horde-only facts (racials, Horde Skyborne, vendors) stay as-is.
- Existing servers that never chose a faction (they got the old Horde default) were reset to neutral once. `/setup faction:Horde` brings Horde wording back.
- Fixed: the name-reservation deep dive said the bot "pings"; it posts a heads-up, no pings.

## 1.4.1 (2026-10-27)
- Terms and Privacy pages moved to https://foreversherpa.github.io (their own repo, ForeverSherpa/foreversherpa.github.io). Bot links updated; `/docs` removed from this repo.

## 1.4.0 (2026-10-27)
App Directory prep.
- Terms of Service and Privacy Policy pages in `/docs`, served by GitHub Pages: /terms.html, /privacy.html, plus a small landing page with the invite link.
- `/mydata`: shows everything stored about you. `/forgetme`: deletes your detail setting and roll-call picks in every server (with a confirm button).
- Removing the bot from a server now deletes that server's settings, roll call, post history and seen-news records (before: only switched off).
- Help spellbook links the Terms and Privacy pages.

## 1.3.3 (2026-10-27)
- Name reservation alerts are back as plain channel posts (no @role pings): 30 minutes before (2:30 PM Central), when it opens (3 PM Central, Oct 27), and on the last day (Nov 3, 10 AM Central). Each posts once per server.
- New `EVENT_POSTS` flag in content.py controls them separately from `NOTIFY`.

## 1.3.2 (2026-10-26)
- Logging: every button press and dropdown pick now logs `event=click` with the control (e.g. `panic:Hunter:heal`, `more_detail:professions`, spellbook page picks), what was picked, and who.
- `event=command` lines now include the person's display name (`who=`) and the options they used (`args=page:plusone`).

## 1.3.1 (2026-10-26)
- 🌿 Plain words button on `/draggedalong` is now a toggle (press again to turn it off), and its confirmation has an ↩️ Undo button.

## 1.3.0 (2026-10-26)
**Plus One mode**, for people whose partner, friend or roommate talked them into WoW.
- `/draggedalong`: a private hub with the night-one survival kit and six buttons:
  - 🧭 Survival kit: moving, quests, five keys, dying, grouping up, world PvP, eating between fights
  - 🆘 I'm dying: pick your class, get three panic buttons (Heal me / Get me out / Get help) that stay put mid-fight
  - 💞 Pick a class together: three questions, a class that pairs with your partner's, and a runner-up
  - 📖 What does that mean?: the first-week starter list
  - 💌 A card for my partner: tips for the person who brought you, postable in the channel (no pings)
  - 🌿 Plain words everywhere: switches your replies to the new level
- `/whatdoesthatmean [term]`: 65+ WoW words and slang with autocomplete, from aggro to zug zug.
- New personal level in `/mysettings`: **Plain words**. Private replies drop the veteran sections and explain jargon the first time it appears.
- Help spellbook has a 💞 Plus One page; the pinned card points newcomers to `/draggedalong`.

**Clips:** until Twitch has a Forever category, posts also show up to 2 WoW clips from the streamers we follow (one each), labeled "not necessarily Forever". Turn off with `CLIPS_LOOSE_UNTIL_CATEGORY` in content.py.

## 1.2.2 (2026-10-26)
- Class cards: every leveling and PvP tip is now "**do this** → benefit". Beta tournament records stay as plain facts.
- New-player tips rewritten the same way. Dropped the ones a Horde PvP player already knows (eat between fights, what a dungeon group is, world PvP exists).
- Renamed the leftover "Forever Countdown" text to Forever Sherpa (audit-log reasons, pin reason, web user agent, README).

## 1.2.1 (2026-10-26)
- Fixed: the 📖 More detail button showed "application didn't respond in time". A log line crashed before the reply was sent.
- Fixed: `/verbosity` saved your choice but never confirmed it (same cause).
- Logging can no longer break a reply, and there's a regression test for the button.

## 1.2.0
- **Detail levels: Brief, Standard, Detailed.**
  - `/verbosity` (admins): how detailed this server's channel posts are.
    Brief = countdown, 🌱 line, pro tip. Standard = adds 🧙 context, new-player tip, did-you-know.
    Detailed = adds deep-dive highlights.
  - `/mysettings` (everyone): your own level for everything the bot sends you privately, in every server.
    Unset = follows the server's level.
  - **📖 More detail** button (replaces 🔎 Deep dive) answers at the reader's level: Brief gets the essentials,
    Standard adds the veteran context, Detailed adds the pro tip and every point.
  - Class tips, keybinds, rotations, `/tips` and quiz results all scale with your level
    (e.g. Detailed class cards add "bind these first" and a starter rotation).
- Database migrates automatically (adds server verbosity and a per-user settings table).

## 1.1.2
- **Notifications off** (`NOTIFY = False` in `content.py`): no @role pings on any post, no standalone
  name-reservation or launch-countdown posts, and no 🔔 button on the pinned card. Daily posts still go out on schedule.
- 🧙 veteran lines rewritten with fuller context: why each change matters, not just what changed.
- ⚔️ pro tips and 🔎 deep dives now use "**do this** → what you get" so every point is actionable.

## 1.1.1
- YouTube videos removed from posts (and no longer fetched). Twitch clips and news stay.
  Flip `SHOW_YOUTUBE` in `content.py` to bring them back.

## 1.1.0 (2026-10-25)
- **Class tips for all nine classes** (`/classtips class:<name>`): what's new in Forever, leveling tips,
  Horde PvP tips, talents worth knowing, and each class's beta-tournament record. Private by default;
  `share:true` posts it for everyone.
- **Roll call → tips:** picking a class on the daily post (or `/pickaclass`) now replies with that class's tips.
- **Class spotlight** in every check-in post, rotating through all classes.
- **`/pinpost`:** posts a "start here" card (countdown, schedule, how to start, key dates, commands) that
  **updates itself after every post** with a link to the latest one. Pins itself if the bot can manage messages.
- **🔔 Toggle pings** button on the card lets members opt in/out of the ping role (needs Manage Roles).
- Spellbook (`/help`) updated: Quest log is now 4 steps, new commands listed; a test fails if any command
  is missing from it.
- **`/keybinds`**: keyboard basics, what each class should bind first plus a starter layout to copy,
  and controller (Gamepad UI) setup.
- **`/macros`**: 2–3 copy-paste macros per class (mouseover heals, interrupts, Cat/Dash…). Macros using
  syntax not yet confirmed for Forever are marked ⚠️ test in-game.
- **`/rotation`**: simple leveling priorities for every spec, using Forever's versions of each class.
- **`/whichclass`**: 5-question quiz that suggests a class (every class can come up), with tip buttons.
- **Class card buttons:** every class card links to that class's tips, keybinds, macros and rotation.
- **Name reservation pings:** 30 minutes before and when it opens (Oct 27, 1 PM Pacific), and on the last day (Nov 3).
- Quest log in `/help` is now 6 steps; pinned card points new players to the quiz and keybinds.
- Database migrates automatically from 1.0 (adds pinned-message columns).

## 1.0.0 (2026-10-25)
- Daily countdown posts with 🌱/🧙 layers, pro tips and deep dives; configurable 1–4 posts/day.
- News (Wowhead, Warcraft Tavern, MassivelyOP), top Twitch clips, top YouTube video.
- Class roll call, `/tips`, `/tourney`, `/faq`, `/dates`, `/countdown`, `/help` spellbook.
- Launch-night pings; raid countdown after launch.
- Structured logging, `/status` diagnostics, Render deploy.
