"""Interface words and ChronoMirage's own notes in Chinese (the game has no text for these)."""
TRAIT = {'Fearless': '无畏', 'Resolute': '坚忍', 'Dynamic': '热情', 'Resourceful': '机智', 'Inspiring': '鼓舞'}
CLS = {'Vanguard': '先锋', 'Assault': '强袭', 'Firepower': '火力', 'Recon': '侦察', 'Support': '支援'}
RAR = {'Myth': '神话', 'Legendary': '传说', 'Epic': '史诗'}
FAC = {'Autobot': '汽车人', 'Decepticon': '霸天虎'}
TYPE = {'Ultimate': '终结技', 'Loop': '循环', 'Passive': '被动', 'Opening': '开场', 'Aura': '光环', 'Combo': '合体技', 'Mechanic': 'Mechanic', 'Active': '主动'}
STAR = {'purple': '紫', 'yellow': '黄', 'red': '红'}
TAG = {'Boost': '强化', 'Immune': '免疫', 'Weaken': '虚弱', 'Shift': '变形', 'Invuln': '免伤', 'DEF Down': '降防', 'Burn': '燃烧', 'Buff': '增益', 'Undying': '不屈',
       'Drain': '抽取', 'DEF Up': '加防', 'Stun': '眩晕', 'Energy Saving': '省能量', 'Field': '领域', 'Freeze': '冰冻', 'Shield': '护盾', 'Attack Down': '降攻',
       'Energy Drain': '削能量', 'Empower': '强化', 'Damage': '伤害', 'Combo': '合体技', 'Survive': '保命', 'Shock': '短路', 'Slow': '减速', 'Reflect': '反弹',
       'Counter': '反击', 'Anti-Heal': '禁疗', 'Defense Down': '降防', 'Control': '控制', 'Bleed': '流血', 'Dispel': '驱散', 'Dodge': '闪避', 'Silence': '沉默',
       'Lifesteal': '吸血', 'Restore': '恢复', 'Haste': '加速', 'Energy': '能量', 'Shield Break': '破盾'}
# ChronoMirage's notes and test results, keyed by the English text on the site
NOTES = {
 'Fire Blade Strike (Loop) hits the enemies in front: the closest frontline enemy plus the two closest backline enemies, rather than both frontline enemies.':
 '循环技攻击的是正前方的敌人：最近的 1 名前排加上最近的 2 名后排，而不是两名前排。',
 'Best unit for boss fights: the missing-health damage on his ultimate is huge against bosses, even though it has a hidden cap.':
 '打 BOSS 最强的角色：终结技的已损失生命伤害对 BOSS 非常高，虽然有隐藏上限。',
 'Invisibility does not protect him from a one-shot.': '隐身不能让他免于被一击秒杀。',
 'King of the Road (Ultimate) hits the enemies in front: the closest frontline enemy plus the two closest backline enemies, rather than both frontline enemies.':
 '终结技攻击的是正前方的敌人：最近的 1 名前排加上最近的 2 名后排，而不是两名前排。',
 'Head-On (Ultimate) hits the enemies in front: the closest frontline enemy plus the two closest backline enemies, rather than both frontline enemies.':
 '终结技攻击的是正前方的敌人：最近的 1 名前排加上最近的 2 名后排，而不是两名前排。',
 '2 yellow stars is the power threshold; before that he struggles in high-HP PvE': '黄2星是强度门槛，在此之前打高血量的 PvE 会比较吃力',
 "Removed bots cannot attack or use skills while out, but Dead End's passive still works while he is removed": '被撤离的角色在离场期间不能攻击，也不能释放技能，但封锁被撤离时，他的被动仍然生效',
 "The missing-Health damage has a hidden cap against bosses that scales with Bluestreak's Attack (author's test, Chaos Soundwave boss)": '已损失生命伤害对 BOSS 有隐藏上限，上限随蓝霹雳的攻击力提高（作者实测，声波 BOSS）',
 'Needs Energy from Optimus Prime + Hook to cast before the opening bombs explode (test: without Hook cast at 01:14, with Hook at 01:21; bombs explode at 01:20)':
 '需要擎天柱和吊钩提供能量，才能赶在开场炸弹爆炸前释放（实测：不带吊钩在 01:14 释放，带吊钩在 01:21 释放；炸弹在 01:20 爆炸）',
 "Can't cast his ultimate while Overheated, so he can't reliably trigger Dead End's Seal": '过热期间无法释放终结技，因此不能稳定触发封锁的封闭效果',
 'Chaos forces the target to attack its allies, but it does not trigger active skills': '混乱会迫使目标攻击自己的队友，但不会释放主动技能',
 'Invincible grants complete immunity to damage, debuffs and control, and cannot be dispelled (Mirage has it during Phantom Slash)': '无敌期间完全免疫伤害、减益和控制，且无法被驱散（幻影释放终结技期间拥有）',
 "When the Chaosed enemy has no allies left, it doesn't attack anyone: Chaos then works like a Stun. Against a lone enemy Mirage keeps it locked down": '被混乱的敌人如果已经没有队友，就不会攻击任何人，混乱此时等同于眩晕。面对单个敌人时，幻影可以一直控住它',
 "Invisible is not burst protection: if one hit takes Mirage from above 60% straight to 0 (e.g. from 100% or 80%), he dies and Invisible doesn't trigger": '隐身防不住爆发：如果一次伤害把幻影从 60% 以上（例如 100% 或 80%）直接打到 0，他会直接战败，隐身不会触发',
}
NOTE_NAMES = {'Chaos (status)': '混乱（状态）', 'Invincible (status)': '无敌（状态）'}
TAKES = {
 'Frenzy': ['迷乱大概是最强的协战单元。注意：这个游戏里，迷乱是红色的，轰隆隆是蓝色的。', '光是被动就已经很好了，因为整场战斗里，敌人的每个终结技都会来得更晚。', '迷乱需要投入：[混乱]一开始只有 1 秒，20 级 2 秒，25 级 3 秒。'],
 'Ravage': ['机器狗是专门克制治疗的。满级时，敌人会有 5 秒完全无法回血。这个效果结束后，就轮到被动接手。', '所以敌人要么回不了血，要么一回血就受惩罚，机器狗两头都管。'],
 'Steeljaw': ['在远征里特别好用，因为那里的敌人通常血量很高：16% 就是很多伤害，也是你这边很多的治疗。', '攻击速度在这个游戏里非常好：角色伤害更高，终结技也攒得更快。命中率则能对付闪避队，例如无限闪避阵容。', '满级时，钢钳打 BOSS 可能仍然比弹射好。抽取效果对 BOSS 会大幅削弱，但攻击速度不会。'],
 'Ramhorn': ['史诗单元里我最喜欢的一个，有点像小号的迷乱。', '1 级时，犀牛能眩晕全体敌人 1.5 秒，而迷乱的[混乱]只有 1 秒。所以在低等级，犀牛其实更强。'],
 'Eject': ['这个就是为 BOSS 挑战准备的，那里唯一重要的就是你的队伍能打多少伤害。', '在你的钢钳升到 20 到 25 级之前，我认为弹射是打 BOSS 的最佳选择。'],
 'Rumble': ['眩晕时间很长，但只有一个目标。而且你不能选择哪个队友获得免疫控制，所以很难围绕它来安排。', '轰隆隆依然不错，因为被动让它的技能是八个单元里最早放出来的，在某些战斗里这很关键。'],
 'Laserbeak': ['对单个输出来说很烦，但只影响一个敌人。激光鸟降低一个敌人 30% 的命中率，而钢钳给你全队 65% 的命中率。'],
 'Ratbat': ['效果不差，问题在时机：没有一直生效的被动，第一次技能大约 13 秒才来，效果又只持续 4 秒。'],
}

# text between tags, on every page
TEXT = {
 'Transformers:': '变形金刚：', 'Eternal War': '永恒之战', 'by': '作者', 'Bot Database': '角色库', 'Bot DB': '角色库', 'Support Units': '协战单元', 'Support': '协战',
 'Tier Maker': '排行榜制作', 'Team Builder': '阵容搭配', 'Articles': '攻略文章', 'Daily Checklist': '每日清单', 'Dailies': '每日', 'Glossary': '效果词典', 'About': '关于本站', 'Privacy Policy': '隐私政策',
 'Made by': '制作：', 'on YouTube. Guides, tier lists and team builds for Transformers: Eternal War. Fan site, not affiliated with Hasbro or the game\'s publisher.': '（YouTube）。《变形金刚：永恒之战》的攻略、强度排行和阵容搭配。玩家自制网站，与 Hasbro 及游戏发行商无关。',
 # database
 'Bot': '角色', 'Database': '数据库',
 "Every bot's skills by level, Supercharge, Talents and Links for Transformers: Eternal War. Tiers from the ChronoMirage tier list. Want your own? Try the": '《变形金刚：永恒之战》全部角色各等级的技能、形态超载、天赋和联结。强度等级来自 ChronoMirage 的排行榜。想自己排？试试',
 '.': '。', 'Tiers': '排行', 'List': '列表', 'Links': '联结', 'Sort': '排序', 'A to Z': '拼音', 'Rarity': '品质', 'Tier': '强度', 'Filters': '筛选', 'Team building reference': '组队参考',
 "on YouTube. Guides, tier lists and team builds. Skill text recorded from the game in December 2026. Effect tags are based on a skill sheet shared by Thunder, R5 of Forged. Fan site, not affiliated with Hasbro or the game's publisher.": '（YouTube）。技能说明取自游戏文件的简体中文文本（2026 年 12 月 23 日版本）。效果标签参考了 Forged 联盟 R5 Thunder 分享的技能表。玩家自制网站，与 Hasbro 及游戏发行商无关。',
 # tier maker
 'Maker': '制作', 'Rank every bot, build a squad, share it with a code. Bot details:': '给所有角色排名、搭配阵容，用分享码发给别人。角色详情：', 'Eternal War Bot Database': '角色库',
 'Save as mine': '存为我的', 'Back to mine': '返回我的', 'Save as image': '存为图片', 'Share code': '分享码', 'Copy as text': '复制文字', 'Undo': '撤销', 'Edit tiers': '编辑等级',
 "Load ChronoMirage's List": '载入 ChronoMirage 排行', 'Reset tiers': '重置等级', 'Clear bots': '清空角色', 'Bots': '角色', 'Clear team': '清空阵容', 'Drop here to remove': '拖到这里移除',
 'Mouse: drag a portrait anywhere, drop it back in Bots to unrank it. Touch: hold a portrait, then drag it to a tier, or tap a bot, then tap a tier. Keys: select a bot, then': '鼠标：拖动头像到任意位置，拖回“角色”区即取消排名。触屏：长按头像后拖到某个等级，或先点角色再点等级。键盘：选中角色后按',
 '–': '–', 'for a tier,': '选择等级，', 'to unrank,': '取消排名，', 'to cancel.': '取消选择。', 'Esc': 'Esc',
 'Spots are numbered like the game: front row 2 · 1, back row 5 · 4 · 3. Drag a bot onto a spot, drag between spots to swap, or drag it out of the formation to remove it. Tapping works too: tap a bot to fill the next empty spot, tap a spot first to choose where it goes, tap two spots to swap, ✕ removes.': '站位编号和游戏一致：前排 2 · 1，后排 5 · 4 · 3。把角色拖到位置上，在位置之间拖动可互换，拖出阵容即移除。也可以点击：点角色会填入下一个空位，先点位置可以指定放哪里，连点两个位置互换，✕ 移除。',
 "on YouTube. Your tier list and team are kept in this browser. Fan site, not affiliated with Hasbro or the game's publisher.": '（YouTube）。你的排行榜和阵容保存在这个浏览器里。玩家自制网站，与 Hasbro 及游戏发行商无关。',
 # daily
 'Tick off your dailies. Every item clears itself at its reset, and the times are shown in your time zone. Your list is saved on this device only.': '逐项勾选每日任务。每一项会在重置时自动清空，时间按你所在的时区显示。清单只保存在这台设备上。',
 'Restore the default list': '恢复默认清单', 'Add an item': '添加项目', 'Name': '名称', 'Group': '分组', 'Resets at': '重置时间', 'Add': '添加',
 "The game resets twice a day. If these times don't match your server, shift them here.": '游戏每天重置两次。如果时间和你的服务器不一致，可以在这里调整。', 'Shift resets by': '重置时间偏移',
 # glossary
 'Effect': '效果', 'status effects and keywords from bot skills in Transformers: Eternal War, what they do, and which bots have them. Tap a portrait to open that bot in the': '',
 ', or filter the database by any effect.': '中查看，也可以按任意效果筛选角色库。', 'Show in Bot Database': '在角色库中查看', 'No bot in the database yet.': '角色库中暂无角色。', 'No effect matches. Try another word.': '没有匹配的效果，换个词试试。',
 "Effect tags are based on a skill spreadsheet built and kindly shared by Thunder, R5 of Forged. Thank you! Definitions are written from the in-game skill text; where the game doesn't explain an effect, the entry says so.": '效果标签参考了 Forged 联盟 R5 Thunder 整理并分享的技能表，非常感谢！游戏自带说明的效果直接使用游戏原文，其余由本站根据技能说明编写。',
 # bot pages
 '← Bot Database': '← 角色库', 'Unreleased · soft launch only': '未上线 · 仅测试服', 'Note from ChronoMirage:': 'ChronoMirage 备注：', 'Read the guide': '阅读攻略', '· ': '· ', '📺': '📺', '·': '·',
 'Skills': '技能', 'Every skill by level, with the star that unlocks each level.': '各等级技能，以及解锁所需的星级。', 'Supercharge': '形态超载', 'Supercharge Costs': '形态超载材料表',
 'Supercharge and Talent': '形态超载与天赋', 'Epic bots have no Supercharge and no Talent.': '史诗角色没有形态超载和天赋。', 'Not recorded yet.': '尚未收录。',
 'The first bot starts the Link. Numbers are the effect at Link Power Lv.10 / 20 / 30, and all linked bots must fight in the same team.': '排在最前面的角色是联结的发起者。数字依次为契合之力 10 / 20 / 30 级时的效果，联结的角色必须同时上阵。',
 '← Previous': '← 上一个', 'Next →': '下一个 →', '404': '404', "This page doesn't exist. It may have moved, or the link has a typo.": '这个页面不存在，可能已经移动，或者链接有误。',
 '3/9': '3/9', '9/9': '9/9', '—': '—', '+': '+',
 # support units
 'Units': '单元', 'All eight Support Units, ranked at max level. The main free source is Expedition: its rewards include Beacons, and you use Beacons to summon Support Units.': '全部八个协战单元，按满级强度排行。免费获取的主要途径是远征：奖励里有协战信标，用协战信标召唤协战单元。',
 'Tier list': '强度排行', 'Skill timing': '技能时间', 'Class attributes': '职业属性', 'Upgrades': '升级', 'Control Resilience': '控制抵抗', "ChronoMirage's take": 'ChronoMirage 的看法',
 'The level next to each line is the Support Unit level that unlocks it.': '每行前面的等级是解锁该效果所需的协战单元等级。', 'When do they use their skill?': '它们什么时候放技能？',
 'It depends on rarity. All Legendary units have the same timing, and so do all Epic units.': '取决于品质。所有传说单元的时间相同，所有史诗单元也相同。',
 'First at about 9 s, then every 13 s': '第一次约 9 秒，之后每 13 秒', 'First at about 13 s, then every 17 s': '第一次约 13 秒，之后每 17 秒', 'Seconds into the battle': '战斗开始后的秒数',
 'Epic timing was measured on the battle timer. Legendary timing is an estimate for now. Rumble is the exception: the passive makes Rumble charge faster when there are more enemies.': '史诗的时间是按战斗计时器实测的，传说的时间目前是估算。轰隆隆例外：敌人越多，被动让它充能越快。',
 'What does each unit give your class?': '各单元给你的职业带来什么？', "Pick your most important bot's class, then compare the second attribute. Attack Speed and Haste are the ones I like the most, so they are listed first.": '选择你最重要的角色的职业，然后比较第二属性。我最喜欢攻击速度和加速，所以排在最前面。',
 'Second attribute (2nd upgrade)': '第二属性（第 2 次升级）', 'First attribute (1st upgrade)': '第一属性（第 1 次升级）', 'Third attribute (3rd upgrade)': '第三属性（第 3 次升级）',
 'Second attribute for all classes in one table': '所有职业的第二属性总表', 'Max values': '满级数值', 'What do upgrades cost?': '升级要多少材料？', 'Every upgrade goes into one class and raises the unit by one level.': '每次升级都投入到一个职业，并让单元提升一级。',
 '1st upgrade': '第 1 次升级', '2nd upgrade': '第 2 次升级', '3rd upgrade': '第 3 次升级', 'Free': '免费', '20 shards': '20 个碎片', 'Unlocks the first attribute for that class.': '解锁该职业的第一属性。',
 'Unlocks the second attribute at half of its max value.': '解锁第二属性，数值为满级的一半。', 'Unlocks the third attribute. After that, bring the other four classes to three before you can go further.': '解锁第三属性。之后要把另外四个职业也升到 3 次，才能继续。',
 'Total shards for one unit, Legendary or Epic: 280 to level 10, 580 to level 15, 980 to level 20, 1,480 to level 25, and 2,080 to level 30.': '单个单元所需碎片总数（传说和史诗相同）：升到 10 级 280，15 级 580，20 级 980，25 级 1,480，30 级 2,080。',
 'Does Control Resilience work?': '控制抵抗有用吗？', 'The game says it reduces the chance of being affected by control effects, and the numbers go up to 800%. I took two Vanguards with 300% Control Resilience into the Soundwave Boss Challenge. He silenced the whole team six times.': '游戏里说它能降低受到控制效果的几率，数值最高到 800%。我带了两个 300% 控制抵抗的先锋去打声波 BOSS 挑战，他把全队沉默了六次。',
 'Silenced 6 out of 6 times': '6 次全部被沉默', "The Silence wasn't any shorter either. That's only one boss, and maybe he has something hidden that cancels it out. But from what I've seen so far, 300% does not make you immune.": '沉默时间也没有变短。这只是一个 BOSS，也许他有隐藏机制抵消了它。但就我目前所见，300% 并不能让你免疫控制。',
 'Skill text and numbers come from the game, version 1.2.19 (December 23, 2026 update).': '技能说明和数值取自游戏 1.2.19 版（2026 年 12 月 23 日更新）的简体中文文本。',
}
# attributes and head tags
ATTR = {
 "Search bots, skills, Links, effects…": '搜索角色、技能、联结、效果…', 'Search': '搜索', 'View': '视图', 'Sort': '排序', 'Bots': '角色', 'Site': '网站', 'Find a bot': '查找角色', 'Find a bot for the team': '查找要上阵的角色',
 'Tier list title': '排行榜标题', 'Team name': '阵容名称', 'Clear': '清空', 'Save as image': '存为图片', 'Share code': '分享码', 'Copy as text': '复制文字', 'Undo': '撤销', 'Edit tiers': '编辑等级', "Load ChronoMirage's List": '载入 ChronoMirage 排行',
 'Reset tiers or clear bots': '重置等级或清空角色', 'Reset tiers': '重置等级', 'Clear bots': '清空角色', 'Back to SS, S, A, B, C, D with the default colours. Bots stay where they are.': '恢复为 SS、S、A、B、C、D 和默认颜色，角色位置不变。',
 'Send every bot back to the pool. Your tiers stay as they are.': '把所有角色放回角色区，等级保持不变。', 'Selected bot': '选中的角色', 'e.g. Daily Shop': '例如：每日商店', 'Search effects or bots: Stun, Shield, Megatron…': '搜索效果或角色：眩晕、护盾、威震天…',
 'Search the glossary': '搜索效果词典', 'Categories': '分类', 'More bots': '更多角色', 'On this page': '本页内容', 'Class': '职业',
 'Legendary: first skill at about 9 seconds, then about every 13 seconds': '传说：第一次技能约在 9 秒，之后约每 13 秒一次', 'Epic: first skill at about 13 seconds, then about every 17 seconds': '史诗：第一次技能约在 13 秒，之后约每 17 秒一次',
}
HEAD = {  # rel -> (title, description)
 '': ('变形金刚：永恒之战 角色库 | ChronoMirage', '《变形金刚：永恒之战》（Transformers: Eternal War）全部角色各等级的技能、形态超载、天赋和联结，附 ChronoMirage 强度排行。'),
 'tier-maker': ('永恒之战 排行榜制作与阵容搭配 | ChronoMirage', '制作你自己的《变形金刚：永恒之战》强度排行，搭配五人阵容并计算性格加成，用分享码发给别人。'),
 'support-units': ('协战单元排行与攻略：变形金刚：永恒之战 | ChronoMirage', '《变形金刚：永恒之战》全部 8 个协战单元的强度排行、各等级技能、释放时间、职业属性和升级顺序。'),
 'glossary': ('永恒之战 效果词典：状态效果说明 | ChronoMirage', '《变形金刚：永恒之战》所有状态效果和关键词的说明：眩晕、封闭、沉默、混乱、短路、磨损、裂隙等，以及拥有它们的角色。'),
 'daily': ('永恒之战 每日清单 | ChronoMirage', '《变形金刚：永恒之战》每日任务清单，按重置时间自动清空，并显示为你当地的时间。'),
 'about': ('关于 tfew.guide | ChronoMirage', 'tfew.guide 由谁制作、有哪些内容、资料来自哪里。'),
 'privacy': ('隐私政策 | ChronoMirage', 'tfew.guide 收集哪些信息，广告、YouTube 和托管服务使用的 Cookie，以及你的选择。'),
}

# code of the two JavaScript pages: exact piece of code -> replacement
_vals = [(f"'{a}'", f"'{b}'") for m in (TRAIT, CLS, RAR, FAC) for a, b in m.items()]
_keys = [(f'{a}:', f'{b}:') for m in (TRAIT, RAR) for a, b in m.items()]
JS_DB = [
 ("const slug=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,'-');", "const slug=s=>s.toLowerCase().replace(/[^a-z0-9\\u4e00-\\u9fff]+/g,'-');const ZS=u=>String(u||'').replace(/(\\d)\\s+(red|yellow|purple)\\s+stars?/,(m,n,c)=>({red:'红',yellow:'黄',purple:'紫'})[c]+n+'星');"),
 ('id:slug(r[0])}', 'id:D.ID[r[0]].id,en:D.ID[r[0]].en}'),
 ('Watch the spotlight video for ${esc(b.n)}', '观看${esc(b.n)}解析视频（英文）'),
 ("const TYC={Ultimate:'#ffe34d',Loop:'#5fe6ff',Passive:'#ff7ad9',Aura:'#b9ff3a',Opening:'#7dffb0',Combo:'#ff9a3c'}", "const TYC={终结技:'#ffe34d',循环:'#5fe6ff',被动:'#ff7ad9',光环:'#b9ff3a',开场:'#7dffb0',合体技:'#ff9a3c'}"),
 ("'Unreleased'", "'未上线'"), ("'Released'", "'已上线'"), ('title="Unreleased: soft launch only" aria-label="Unreleased"', 'title="未上线：仅测试服" aria-label="未上线"'),
 ("K[k][0]),b.n,", "K[k][0]),b.n,b.en,"), ("||b.n.toLowerCase().includes(q))return''", "||b.n.toLowerCase().includes(q)||b.en.toLowerCase().includes(q))return''"),
 ("text:[o,...m,t.replace", "text:[o,...m,...[o,...m].map(n=>byN[n]?byN[n].en:''),t.replace"), ("'link'].join", "'link','联结'].join"),
 ("{f:'Faction',r:'Rarity',tr:'Trait',c:'Class',st:'Status'}", "{f:'阵营',r:'品质',tr:'性格',c:'职业',st:'状态'}"),
 ('aria-label="Effect" hidden><span>Effect</span>', 'aria-label="效果" hidden><span>效果</span>'), ('aria-label="Filter by effect"><option value="">Any effect</option>', 'aria-label="按效果筛选"><option value="">任意效果</option>'),
 ('What do these mean?', '这些是什么意思？'), ('Clear filters</button>`', '清除筛选</button>`'), ("?'Supercharge':'')", "?'形态超载':'')"), ("return'Supercharge';return'Talent'", "return'形态超载';return'天赋'"),
 ('aria-label="linked with"', 'aria-label="联结"'),
 ("The first bot starts the Link. The numbers are the effect at Link Power <b>Lv.10 / 20 / 30</b>. All linked bots must fight in the same team.", '排在最前面的角色是联结的发起者。数字依次为契合之力 <b>10 / 20 / 30 级</b>时的效果。联结的角色必须同时上阵。'),
 ('Links ${n} starts (${own.length})', '${n}发起的联结（${own.length}）'), ("${n} doesn't start any Link.", '${n}没有发起任何联结。'), ('Links ${n} is a member of (${mem.length})', '${n}参与的联结（${mem.length}）'),
 ("const SHY={Thundercracker:'Thunder&shy;cracker',Motormaster:'Motor&shy;master',Bonecrusher:'Bone&shy;crusher',Trailbreaker:'Trail&shy;breaker',Cliffjumper:'Cliff&shy;jumper',Sunstreaker:'Sun&shy;streaker'};", 'const SHY={};'),
 ('in ${esc(h)}</span>', '见：${esc(h)}</span>'), ('aria-label="Tier ${b.t}"', 'aria-label="${b.t}级"'), ('aria-label="Tier ${t}"', 'aria-label="${t}级"'), ('[`Tier ${t}`,', '[`${t} 级`,'), ('>Tier ${b.t}</span>', '>${b.t} 级</span>'),
 ('${vis.length} of ${bots.length} bots', '${vis.length} / ${bots.length} 名角色'), ('${lks.length} of ${LK.length} Links', '${lks.length} / ${LK.length} 个联结'),
 ('aria-label="Clear the ${esc(K[eff][0])} filter">Effect: ', 'aria-label="清除${esc(K[eff][0])}筛选">效果：'), ('No Link matches. Try another word or clear the filters.', '没有匹配的联结，换个词或清除筛选试试。'),
 ("${lks.length} Link${lks.length>1?'s':''} also match${lks.length>1?'':'es'}</span><b>Show Links</b>", '另有 ${lks.length} 个联结匹配</span><b>查看联结</b>'), ('No bot matches. Try another word or clear the filters.', '没有匹配的角色，换个词或清除筛选试试。'),
 ('a.n.localeCompare(b.n)', "a.n.localeCompare(b.n,'zh-CN')"),
 ("'Clear this filter':(l?'Show every Link with ':'Show every bot with ')+esc(d[0])", "'清除此筛选':(l?'查看所有带有该效果的联结：':'查看所有带有该效果的角色：')+esc(d[0])"), ('>Open the glossary</a>', '>打开效果词典</a>'),
 ('title="Unlocks at ${esc(u)}" aria-label="Unlocks at ${esc(u)}"', 'title="${ZS(u)}解锁" aria-label="${ZS(u)}解锁"'), ("s[1]!=='Combo'", "s[1]!=='合体技'"),
 ('Tested notes from ChronoMirage', 'ChronoMirage 实测备注'), ('<h4>No Supercharge</h4>Epic bots have no Charge and no Talents.', '<h4>没有形态超载</h4>史诗角色没有形态超载和天赋。'), ('<h4>No Talents</h4>Epic bots have no Charge and no Talents.', '<h4>没有天赋</h4>史诗角色没有形态超载和天赋。'),
 ("<h4>Not recorded yet</h4>${esc(b.n)}'s Supercharge hasn't been added yet.", '<h4>尚未收录</h4>${esc(b.n)}的形态超载尚未添加。'), ("<h4>Not recorded yet</h4>${esc(b.n)}'s Talent hasn't been added yet.", '<h4>尚未收录</h4>${esc(b.n)}的天赋尚未添加。'),
 ('Bonuses at Charge Lv.40', '超载 40 级时的加成'), ('<div>Health Bonus</div>', '<div>生命加成</div>'), ('<div>Attack Bonus</div>', '<div>攻击加成</div>'), ('<div>Defense Bonus</div>', '<div>防御加成</div>'), ('Supercharge effects', '形态超载效果'),
 ('>Exclusive</span>', '>专属</span>'), ("'Not recorded yet'", "'尚未收录'"), ('Needs exclusive Mythic calibrators: 3 for the first effect, all 9 for the second.', '需要神话专属校准仪：3 个激活第一个效果，9 个全部激活第二个效果。'),
 ('Total calibration bonuses', '校准总加成'), ('Calibration bonuses not recorded yet.', '校准加成尚未收录。'), ('aria-label="Close"', 'aria-label="关闭"'), ('? Unreleased · soft launch only', '? 未上线 · 仅测试服'),
 ('How to get:', '获取方式：'), ('<b>Notes:</b>', '<b>备注：</b>'), ('Skills (${nSk})', '技能（${nSk}）'), ('>Supercharge</button>', '>形态超载</button>'), ('>Talent</button>', '>天赋</button>'), ('Links (${nLk})', '联结（${nLk}）'),
 ('Stars under a level = the star needed to unlock it: ', '等级下方的星星 = 解锁所需的星级：'), ('">purple</b>, ', '">紫</b>、'), ('">yellow</b>, ', '">黄</b>、'), ('">red</b>.', '">红</b>。'),
 ('Trait bonuses</h3>', '性格加成</h3>'), ("'tew-db'", "'tew-db-zh'"),
 ("href=\"/bots/", "href=\"/zh/bots/"), ("location.href='/bots/'", "location.href='/zh/bots/'"), ("location.replace('/bots/'", "location.replace('/zh/bots/'"), ("startsWith('/bots/')", "startsWith('/zh/bots/')"), ('href="/glossary/', 'href="/zh/glossary/'),
] + _vals + _keys
JS_TM = [
 ("title:'My Eternal War Tier List'", "title:'我的永恒之战排行榜'"), ("'My Eternal War Teams'", "'我的永恒之战阵容'"), ("'My Eternal War Team'", "'我的永恒之战阵容'"),
 ('That team already has this bot.', '这支队伍里已经有这个角色了。'), ("'Shared '+(p.kind==='tl'?'tier list':'team')+' loaded.'", "'已载入分享的'+(p.kind==='tl'?'排行榜':'阵容')+'。'"), ('Saved as your own.', '已存为你自己的。'),
 ("Share your ${kind==='tl'?'tier list':MT()?'teams':'team'}", "分享你的${kind==='tl'?'排行榜':'阵容'}"), ('Send the code or the link. Anyone who opens the link, or pastes the code here, sees exactly what you made.', '把分享码或链接发给别人。对方打开链接，或在这里粘贴分享码，就能看到你做的内容。'),
 ('>Copy code<', '>复制分享码<'), ('>Copy link<', '>复制链接<'), ("Open someone else's code", '打开别人的分享码'), ('Paste a code or a link here', '在这里粘贴分享码或链接'), ('>Open code<', '>打开<'), ('data-close>Close<', 'data-close>关闭<'),
 ('Selected. Press Ctrl+C or Cmd+C to copy.', '已选中，按 Ctrl+C 或 Cmd+C 复制。'), ('Code copied.', '分享码已复制。'), ('Link copied.', '链接已复制。'), ('That code does not look right. Paste the whole code or link.', '分享码不正确，请粘贴完整的分享码或链接。'),
 ("'Team <b>Builder</b>':'Tier <b>Maker</b>'", "'阵容<b>搭配</b>':'排行榜<b>制作</b>'"), ("(mode==='tm'?'Team Builder':'Tier Maker')+' | Transformers: Eternal War | ChronoMirage'", "(mode==='tm'?'阵容搭配':'排行榜制作')+' | 变形金刚：永恒之战 | ChronoMirage'"),
 ('You are viewing a shared tier list. Your own board is safe until you save this one.', '你正在查看别人分享的排行榜。在你保存它之前，你自己的排行榜不会受影响。'), ('You are viewing a shared team. Your own team is safe until you save this one.', '你正在查看别人分享的阵容。在你保存它之前，你自己的阵容不会受影响。'),
 ('title="Unreleased: soft launch only"', 'title="未上线：仅测试服"'), ('aria-label="Tier ${i+1} name"', 'aria-label="第 ${i+1} 个等级的名称"'), ('aria-label="Change colour"', 'aria-label="更改颜色"'), ('aria-label="Move tier up"', 'aria-label="上移"'), ('aria-label="Move tier down"', 'aria-label="下移"'), ('aria-label="Delete tier"', 'aria-label="删除等级"'), ('+ Add tier', '+ 添加等级'),
 ('b.name.toLowerCase().includes(qq)', '(b.name+" "+b.en).toLowerCase().includes(qq)'), ('No bot matches that name.', '没有匹配的角色。'), ('Every bot is ranked. Drag one back here to unrank it.', '所有角色都已排名。拖回这里可取消排名。'), ('${pool.length} unranked of ${BOTS.length}', '未排名 ${pool.length} / ${BOTS.length}'),
 ('Move ${esc(b.name)} to</span>', '把${esc(b.name)}移到</span>'), ('>Unrank<', '>取消排名<'), ('</svg>View bot info<', '</svg>查看角色信息<'), ('title="Opens in a new tab"', 'title="在新标签页打开"'), ('data-to="close">Close<', 'data-to="close">关闭<'), ('data-to="cancel">Cancel<', 'data-to="cancel">取消<'), ("'Tier colour'", "'等级颜色'"), ('<div class="pt">Tier colour</div>', '<div class="pt">等级颜色</div>'), ('aria-label="Colour ${k+1}"', 'aria-label="颜色 ${k+1}"'),
 ('Keep at least one tier.', '至少保留一个等级。'), ('Loaded the ChronoMirage tier list. Undo to go back.', '已载入 ChronoMirage 排行榜，可撤销。'), ('No bots on the board.', '榜上没有角色。'), ('All bots are back in the pool. Undo to go back.', '所有角色已放回角色区，可撤销。'),
 ('<b>Reset tiers</b><small>Back to SS–D and the default colours. Bots stay.</small>', '<b>重置等级</b><small>恢复 SS–D 和默认颜色，角色不变。</small>'), ('<b>Clear bots</b><small>Every bot back to the pool. Tiers stay.</small>', '<b>清空角色</b><small>所有角色放回角色区，等级不变。</small>'),
 ('Tiers reset. Bots from renamed or extra tiers went back to the pool. Undo to go back.', '等级已重置。改名或新增等级里的角色已放回角色区，可撤销。'), ('Tiers reset to SS, S, A, B, C, D. Undo to go back.', '已恢复为 SS、S、A、B、C、D，可撤销。'),
 ("'\\n\\nOpen it: '", "'\\n\\n打开：'"), (".join(', ')||'-'}`", ".join('、')||'-'}`"), ('Tier list copied as text, with a link.', '排行榜已复制为文字，并附上链接。'), ('Copy your tier list', '复制你的排行榜'),
 ("name:'5 of the same Trait'", "name:'5 个相同性格'"), ("name:'5 different Traits'", "name:'5 个不同性格'"), ('4 of the same Trait', '4 个相同性格'), ('3 of one Trait + 2 of another', '3 个相同性格 + 另外 2 个相同性格'), ("'3 of the same Trait'", "'3 个相同性格'"),
 ("M?'Clear teams':'Clear team'", "'清空阵容'"), ('aria-label="Team Builder mode"', 'aria-label="阵容搭配模式"'), ('>Single team<', '>单支队伍<'), ('>Multiple teams<', '>多支队伍<'), ('aria-label="Number of teams"', 'aria-label="队伍数量"'), ('>2 teams<', '>2 支队伍<'), ('>3 teams<', '>3 支队伍<'), ('</span>Same bot in more than one team<', '</span>允许同一角色出现在多支队伍<'),
 ('A bot can be in more than one team, but only once per team.', '同一角色可以出现在多支队伍，但每队只能有一个。'), ('Each bot can only be in one team.', '每个角色只能在一支队伍里。'),
 (' Drag a bot onto a spot, drag between spots to swap, or drag it out of the teams to remove it. Tapping works too: tap a bot to fill the next empty spot, tap a spot first to choose where it goes, tap two spots to swap, ✕ removes.', '把角色拖到位置上，在位置之间拖动可互换，拖出队伍即移除。也可以点击：点角色会填入下一个空位，先点位置可以指定放哪里，连点两个位置互换，✕ 移除。'),
 ('Spots are numbered like the game: front row 2 · 1, back row 5 · 4 · 3. Drag a bot onto a spot, drag between spots to swap, or drag it out of the formation to remove it. Tapping works too: tap a bot to fill the next empty spot, tap a spot first to choose where it goes, tap two spots to swap, ✕ removes.', TEXT['Spots are numbered like the game: front row 2 · 1, back row 5 · 4 · 3. Drag a bot onto a spot, drag between spots to swap, or drag it out of the formation to remove it. Tapping works too: tap a bot to fill the next empty spot, tap a spot first to choose where it goes, tap two spots to swap, ✕ removes.']),
 ('lab=`Team ${t}, spot ${i%5+1}`', 'lab=`队伍 ${t}，位置 ${i%5+1}`'), ('${lab}, empty', '${lab}，空'), ('aria-label="Remove ${esc(b.name)}"', 'aria-label="移除${esc(b.name)}"'), ('<p class="lt">Team ${t+1}</p>', '<p class="lt">队伍 ${t+1}</p>'), ('No bot matches.', '没有匹配的角色。'),
 ("['All',...TRAITS]", "['全部',...TRAITS]"), ("t==='All'", "t==='全部'"), ("t!=='All'", "t!=='全部'"), ("ch.dataset.tf==='All'", "ch.dataset.tf==='全部'"),
 ("lab=`Position ${i+1} (${i<2?'front':'back'} row)`", "lab=`${i+1} 号位（${i<2?'前排':'后排'}）`"), ("${i<2?'Front':'Back'}", "${i<2?'前排':'后排'}"), ('<p class="lt">Front row</p>', '<p class="lt">前排</p>'), ('margin-top:14px">Back row</p>', 'margin-top:14px">后排</p>'),
 ('<p class="sumh">Trait bonus</p>', '<p class="sumh">性格加成</p>'), ('<b>ATK +${bonus.a}%</b><b>HP +${bonus.h}%</b>', '<b>攻击 +${bonus.a}%</b><b>生命 +${bonus.h}%</b>'), (' · Inspiring counted as the best Trait for this team', ' · 鼓舞已按对本队最有利的性格计算'), ('No bonus yet', '暂无加成'),
 ('Add at least 3 bots.', '至少放入 3 个角色。'), ('Needs 3 of one Trait, or 5 different Traits.', '需要 3 个相同性格，或 5 个不同性格。'), ('<p class="sumh">Traits</p>', '<p class="sumh">性格</p>'),
 ("n+(n>1?' repeated bots were':' repeated bot was')+' taken out.'", "'已移除 '+n+' 个重复角色。'"), ("'A bot can now be in more than one team.'", "'现在同一角色可以出现在多支队伍。'"), ("'Each bot in one team only. '+n+(n>1?' repeats were':' repeat was')+' taken out.'", "'每个角色只能在一支队伍，已移除 '+n+' 个重复角色。'"), ("'Each bot can now be in one team only.'", "'现在每个角色只能在一支队伍。'"),
 ("(MT()?' is already in a team.':' is already in the team.')", "'已经在队伍里了。'"), ('No free spot for this bot. Tap a spot first to replace that bot.', '没有空位了。先点一个位置，再选角色替换。'), ('Team is full. Tap a spot first to replace that bot.', '队伍已满。先点一个位置，再选角色替换。'),
 ("'Tier list'", "'排行榜'"), ('Made with the ChronoMirage Tier Maker · tfew.guide', '用 ChronoMirage 排行榜制作生成 · tfew.guide'), ('Made with the ChronoMirage Team Builder · tfew.guide', '用 ChronoMirage 阵容搭配生成 · tfew.guide'),
 ("team.name||'Team'", "team.name||'阵容'"), ('`ATK +${b.a}%   HP +${b.h}%`', '`攻击 +${b.a}%   生命 +${b.h}%`'), ("'No Trait bonus'", "'无性格加成'"), ("'FRONT ROW'", "'前排'"), ("'BACK ROW'", "'后排'"),
 ('<h3>Your image</h3><p>Long-press the image to save it to your photos, or use Download.</p>', '<h3>你的图片</h3><p>长按图片保存到相册，或点击下载。</p>'), ('alt="Exported image"', 'alt="导出的图片"'), ('text-decoration:none">Download</a>', 'text-decoration:none">下载</a>'), ('Image saved to your downloads.', '图片已保存到下载文件夹。'),
 ("multi.name||'Teams'", "multi.name||'阵容'"), ("n+' teams'+(multi.dup?' · a bot can be in more than one team':'')", "n+' 支队伍'+(multi.dup?' · 允许同一角色出现在多支队伍':'')"), ("'TEAM '+(t+1)", "'队伍 '+(t+1)"), ("+' removed from the team.'", "+'已移出队伍。'"),
] + [v for v in _vals if v[0].strip("'") in {**TRAIT, **CLS}] + _keys
JS_DAILY = [
 ("n:'Coalition Duel'", "n:'超纬对决'"), ("n:'Chaos Invasion'", "n:'暗黑入侵'"), ("n:'Chaos Fortress & Trait Challenge'", "n:'暗黑要塞和性格挑战'"), ("n:'Time Portal'", "n:'时空传送'"), ("n:'Energy Scramble'", "n:'能量争夺战'"),
 ("s:'Boss challenges'", "s:'BOSS 挑战'"), ("n:'Move gear and upgrades to your boss carry (Bluestreak)'", "n:'把装备和养成转给打 BOSS 的主力（蓝霹雳）'"), ("n:'Prelude'", "n:'攻坚'"), ("t:'Alliance page'", "t:'联盟页面'"), ("n:'Alliance War'", "n:'联盟演习'"),
 ("n:'Tactical Drill'", "n:'战术演练'"), ("w:'do it with the bosses'", "w:'和 BOSS 一起打'"), ("n:'Battle Against Evil'", "n:'强敌歼灭战'"), ("s:'Back to your normal team'", "s:'换回平时的队伍'"), ("n:'Move gear and upgrades back to your normal team'", "n:'把装备和养成转回平时的队伍'"),
 ("n:'Expedition Dash'", "n:'远征'"), ("n:'Arena'", "n:'竞技场'"), ("toLocaleTimeString([]", "toLocaleTimeString('zh-CN'"), ("toLocaleDateString([]", "toLocaleDateString('zh-CN'"), ("k===0?'today':k===1?'tomorrow'", "k===0?'今天':k===1?'明天'"),
 ("'Every 2 days · next reset: '+dayName(nx)+' at '+tm(nx)", "'每 2 天一次 · 下次重置：'+dayName(nx)+' '+tm(nx)"), ("'resets at '+tm(nextReset(i.h))+(i.w?', '+i.w:'')", "tm(nextReset(i.h))+' 重置'+(i.w?'，'+i.w:'')"), (".replace(/^r/,'R')", ''),
 ("+' h '+", "+' 小时 '+"), ("+' min'", "+' 分'"), ("'Other':'Resets at '+tm(nextReset(g.hour))", "'其他':tm(nextReset(g.hour))+' 重置'"), ('Wrong day? Switch', '日期不对？切换'), ('aria-label="Remove \'+esc(i.n)', 'aria-label="移除\'+esc(i.n)'),
 ("<span>Until the '+esc(tm(t))+' reset</span>", "<span>距离 '+esc(tm(t))+' 重置</span>") , ("'Done today: '+dn", "'今日完成：'+dn"), ("' · All done'", "' · 全部完成'"), ("+k+' h</option>'", "+k+' 小时</option>'"), ("'Your time zone: '", "'你的时区：'"), (".replace(/_/g,' ')+'.'", ".replace(/_/g,' ')+'。'"),
]

# articles
TEXT.update({
 'Bot guide': '角色攻略', 'Test report': '测试报告', 'Reference': '资料', 'Tips': '技巧', 'Strategy': '策略', 'December 2026': '2026年12月', 'November 2026': '2026年11月', '← Older': '← 上一篇', 'Newer →': '下一篇 →',
 'Bot guides, tier lists and test reports for Transformers: Eternal War, written from the ChronoMirage videos. Skills for every bot are in the': '《变形金刚：永恒之战》的角色攻略、强度排行和测试报告，根据 ChronoMirage 的视频整理。每个角色的技能见',
 'By ChronoMirage · Make your own with the': '作者：ChronoMirage · 自己排一份：', 'By ChronoMirage · Bot details in the': '作者：ChronoMirage · 角色详情见', 'By ChronoMirage ·': '作者：ChronoMirage ·', 'Skills in the database →': '在角色库查看技能 →', 'Tier List': '强度排行',
})
ATTR['More articles'] = '更多文章'
HEAD['articles'] = ('变形金刚：永恒之战 攻略文章 | ChronoMirage', '《变形金刚：永恒之战》的角色攻略、强度排行和测试报告，根据 ChronoMirage 的视频整理。')
# slug -> (title, h1, description)
ART = {
 'haste-increases-attack-speed': ('测试报告：加速真的会提升攻击速度', '测试报告：加速真的会提升<b>攻击速度</b>', '同样的队伍，同样的 BOSS，腿部核心多给 30 点加速：两个角色的攻击都快了约 15%。终结技、动画和冷却也一起检查了。'),
 'supercharge-costs': ('形态超载材料：脉冲电池、稳态能量体和 Cosmic Originite', '形态超载<b>材料表</b>', '形态超载从 1 级到 40 级每一级的花费，解锁每个效果需要多少材料，附计算器。'),
 'star-upgrade-costs': ('升星花费：碎片、副本和概率提升召唤保底', '升星<b>花费</b>', '神话、传说和史诗角色每颗星需要的碎片，以及副本数和保底抽数，附计算器。'),
 'tier-list-december-2026': ('变形金刚：永恒之战 强度排行（2026年12月）', '永恒之战<b>强度排行</b>，2026年12月', '全部 38 个角色从 SS 到 D 的排名，以及每个位置的理由。'),
 'hound-guide': ('探长攻略：让运气任你摆布', '探长攻略：<b>让运气任你摆布</b>', '全息光域、他的形态超载和天赋，以及和警车的比较。'),
 'mirage-chaos-explained': ('幻影好不好？混乱详解', '幻影好不好？<b>混乱详解</b>', '混乱到底有什么用，两个测试结果，以及为什么他要大黄蜂而不要爵士。'),
 'dead-end-guide': ('封锁攻略：挑选队友的三条规则', '封锁攻略：<b>挑选队友的三条规则</b>', '不要控制型终结技，放得勤，错开时间，以及适合他的角色。'),
 'motormaster': ('我严重低估了汽车大师', '我严重低估了<b>汽车大师</b>', '写错的英文技能说明，为什么先锋很重要，以及高星的他会变成什么样。'),
 'prowl-guide': ('警车攻略：敌人的技能如何 74% 失效', '警车攻略：<b>敌人的技能如何 74% 失效</b>', '战场分析，74% 是怎么算出来的，以及如何尽早放出第一个终结技。'),
 'swoop-guide': ('飞标攻略：B 级，直到 9/9 天赋', '飞标攻略：<b>B 级，直到 9/9 天赋</b>', '他的技能，为什么是 B 级，以及集齐 9 个专属校准仪后会变成什么。'),
 'things-you-might-miss': ('永恒之战里你可能忽略的东西', '你可能<b>忽略</b>的东西', '活动商店最划算的东西，两个最好的战斗核心，战士考核满星的窍门，以及 12 月 2 日更新意味着什么。'),
 'optimus-prime-has-no-weakness': ('擎天柱没有弱点', '擎天柱<b>没有弱点</b>', '为什么你秒不掉他也磨不死他，以及怎么培养他。'),
 'thundercracker-guide': ('惊天雷攻略：最好的零氪输出', '惊天雷攻略：<b>最好的零氪输出</b>', '定时炸弹怎么运作，为什么他需要擎天柱和吊钩，以及该培养什么。'),
 'how-to-counter-starscream': ('如何克制红蜘蛛和救护车', '如何克制<b>红蜘蛛</b>和救护车', '他们的控制技能打的是你攻击力最高的角色。让坦克成为那个角色，输出就自由了。'),
}
MSG = {'lang': 'zh-CN', 'level': '{} 级', 'star': '{c}{n}星', 'unlock': '{}解锁', 'sclv': '（技能「{}」{} 生效）', 'and': '、', 'colon': '：', 'dot': '。', 'bots': '{} 名角色', 'links': '{} 个联结',
       'watch': '观看{}解析视频（英文）', 'starts': '{}发起的联结（{}）', 'member': '{}参与的联结（{}）', 'more': '更多 {} 级角色', 'charge': '超载 40 级时：生命 +{}，攻击 +{}，防御 +{}，{} +{}。各等级材料见',
       'cal': '9/9 校准总加成：{}。', 'gloss': '《变形金刚：永恒之战》角色技能中的 {} 种状态效果和关键词：各有什么作用，哪些角色拥有。点击头像可在', 'max': '{}，满级 {}', 'tested': 'ChronoMirage 实测', 'talent': '天赋：{}',
       'indb': '角色库中的{}', 'and2': '和', 'bot_title': '{0}（{1}）技能、形态超载与天赋 | 变形金刚：永恒之战', 'bot_desc': '《变形金刚：永恒之战》{0}（{1}）：{rar}、{tr}、{cls}（{fac}）。各等级技能及解锁星级{extra}。ChronoMirage 强度：{tier} 级。', 'extra': '、形态超载和天赋',
       'nf': '找不到页面 | ChronoMirage', 'nfd': '这个页面不存在。', 'dbname': '角色库', 'h1about': '关于 <b>tfew.guide</b>', 'h1priv': '隐私<b>政策</b>', 'arts_h1': '永恒之战 <b>攻略文章</b>', 'foot': ('效果词典', '关于本站', '隐私政策'), 'ad': '广告'}
