Haste is one of the stats you can push on every bot, but the English description never really says what it does. The Chinese version of the game calls it 加速 ("speed-up") and describes it as speeding up both normal attacks and skill cooldowns. So I tested it: same team, same boss, the only difference being 30 extra Haste. The short answer is yes, Haste really does increase attack speed. 30 Haste made both bots attack about 15% faster.

## The setup

I ran the same boss stage twice with only two bots, Thundercracker and Skywarp. The only thing I changed between the two runs was the Leg Core. In one run both bots had a Lv.200 Leg Core, which gives them +30 Haste each. In the other run the Leg Core slot was empty. Nothing else changed: same level, same stars, same skills.

<figure><img src="/img/haste-leg-core.webp" width="830" height="640" alt="Thundercracker before and after the Leg Core: power 228K with an empty Leg Core slot, 252K with a Lv.200 Leg Core" loading="lazy"><figcaption>The only change between the two runs: a Lv.200 Leg Core (+30 Haste) on both bots.</figcaption></figure>

To measure the speed, I went through both recordings frame by frame and watched each bot's Energy bar. Every normal attack adds about 1,000 Energy, so each jump of the bar marks one attack. The times below are seconds of the recording, which plays at normal speed. They are not the in-game battle timer, which runs about 20% slower than real time.

## Result 1: normal attacks are about 15% faster

<figure><img src="/img/haste-attack-speed.gif" width="620" height="352" alt="Side-by-side clip: Thundercracker with +30 Haste attacks every 1.57 seconds, without it every 1.81 seconds" loading="lazy"><figcaption>Two runs side by side. With +30 Haste (left), Thundercracker attacks every 1.57 seconds; without it (right), every 1.81 seconds.</figcaption></figure>

| Bot | Without extra Haste | With +30 Haste | Faster by |
| --- | --- | --- | --- |
| Thundercracker | one attack every 1.81 s | one attack every 1.57 s | about 15% |
| Skywarp | one attack every 1.97 s | one attack every 1.70 s | about 16% |

These numbers were very steady. Thundercracker's attacks were 1.57 seconds apart almost every single time with the Leg Core, and 1.80 to 1.86 seconds apart without it, over more than a dozen attacks in each run. Both bots sped up by the same amount, so **30 Haste is worth roughly +15% attack speed**.

"15% faster" here means 15% more attacks in the same amount of time. The gap between attacks shrinks a little less than that, because the interval is the base interval divided by 1.15. That's also how other attack speed bonuses work in my tests: bonuses from different sources add together, and the interval is the base interval divided by (1 + total bonus).

## Result 2: Ultimates come sooner, through Energy

Faster attacks mean more Energy, so the Ultimate comes around sooner too.

- **Thundercracker:** 22.0 seconds between Ultimates without the Leg Core, 19.2 seconds with it. That's about 15% faster, the same as his attack speed, so his faster Ultimates come from the extra attacks.
- **Skywarp:** almost no difference (about 19.1 vs 18.8 seconds). About 5.8 seconds of every cycle is his Ultimate itself, when he doesn't attack and gains no Energy, and Haste doesn't shorten that part. I also only got one full cycle without the Leg Core, so treat this one with care.

## Result 3: animations of Ultimates and opening skills are not faster

Haste does not speed up animations:

- **Thundercracker's opening skill (Heat Wave):** the first damage number appears about 0.45 seconds after the battle timer starts in both runs.
- **Thundercracker's Ultimate:** about 1.7 seconds of animation in both runs.
- **Skywarp's Ultimate:** about 5.8 seconds from casting it to his next normal attack in both runs.

## What about skill cooldowns?

This is the part I couldn't fully confirm. The easiest Loop skill to spot is Thundercracker's Time Bomb, where he throws three red orbs at the target. Two things point to Haste speeding it up as well:

- **First Time Bomb after the battle starts:** 6.2 seconds without the Leg Core, 5.1 seconds with it. That's about 20% sooner.
- **Shortest gap between two Time Bombs:** 13.9 seconds without the Leg Core, 12.1 to 12.3 seconds with it. That's about 13% faster.

But there were only a handful of clean casts. The boss's skills cover the screen, and its Silence and Thundercracker's own Ultimate can delay a cast, so some gaps were much longer. It fits what the Chinese description says, but I'd want a cleaner test before calling it proven.

## Takeaways

- **Haste really increases attack speed.** 30 Haste gave about +15% attack speed on both Thundercracker and Skywarp. I don't know yet whether every point of Haste is worth the same, so don't assume 60 Haste gives exactly +30%.
- **Bots that rely on normal attacks gain the most.** More attacks mean more damage, more on-hit effects and more Energy, so their Ultimates come sooner too.
- **Haste doesn't speed up animations**, so bots that spend a long time in their Ultimate (like Skywarp) gain less from it on the Ultimate side.
- **Skill cooldowns probably speed up too**, by a similar amount, but that still needs a cleaner test.
