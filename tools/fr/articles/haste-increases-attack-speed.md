L’Accélération est une statistique que l’on peut augmenter sur tous les Bots, mais sa description anglaise ne dit jamais vraiment ce qu’elle fait. La version chinoise du jeu l’appelle 加速 (« accélérer ») et explique qu’elle rend plus rapides les attaques normales et les temps de recharge. J’ai donc testé : même équipe, même boss, avec pour seule différence 30 points d’Accélération en plus. La réponse courte : oui, l’Accélération augmente bien la vitesse d’attaque. Avec 30 d’Accélération, les deux Bots ont attaqué environ 15 % plus vite.

## Le dispositif

J’ai fait deux fois le même niveau de boss avec seulement deux Bots, Thundercracker et Skywarp. La seule chose changée entre les deux essais est le Noyau de Jambe. Dans l’un, les deux Bots avaient un Noyau de Jambe niv. 200, qui leur donne +30 d’Accélération chacun. Dans l’autre, l’emplacement était vide. Rien d’autre n’a changé : même niveau, mêmes étoiles, mêmes aptitudes.

<figure><img src="/img/haste-leg-core.webp" width="830" height="640" alt="Thundercracker avant et après le Noyau de Jambe : puissance 228K sans, 252K avec un Noyau de Jambe niv. 200" loading="lazy"><figcaption>Le seul changement entre les deux essais : un Noyau de Jambe niv. 200 (+30 d’Accélération) sur les deux Bots.</figcaption></figure>

Pour mesurer la vitesse, j’ai regardé les deux enregistrements image par image en suivant la barre d’énergie de chaque Bot. Chaque attaque normale ajoute environ 1 000 points d’énergie, donc chaque saut de la barre correspond à une attaque. Les temps ci-dessous sont des secondes de l’enregistrement, lu à vitesse normale. Ce n’est pas le chrono du combat, qui avance environ 20 % plus lentement que le temps réel.

## Résultat 1 : les attaques normales sont environ 15 % plus rapides

<figure><img src="/img/haste-attack-speed.gif" width="620" height="352" alt="Comparaison côte à côte : Thundercracker avec +30 d’Accélération attaque toutes les 1,57 seconde, sans toutes les 1,81 seconde" loading="lazy"><figcaption>Les deux essais côte à côte. Avec +30 d’Accélération (à gauche), Thundercracker attaque toutes les 1,57 seconde ; sans (à droite), toutes les 1,81 seconde.</figcaption></figure>

| Bot | Sans Accélération en plus | Avec +30 d’Accélération | Plus rapide de |
| --- | --- | --- | --- |
| Thundercracker | une attaque toutes les 1,81 s | une attaque toutes les 1,57 s | environ 15 % |
| Skywarp | une attaque toutes les 1,97 s | une attaque toutes les 1,70 s | environ 16 % |

Ces chiffres étaient très stables. Les attaques de Thundercracker étaient espacées de 1,57 seconde presque à chaque fois avec le Noyau de Jambe, et de 1,80 à 1,86 seconde sans, sur plus d’une douzaine d’attaques par essai. Les deux Bots ont accéléré d’autant, donc **30 d’Accélération valent à peu près +15 % de vitesse d’attaque**.

« 15 % plus vite » veut dire ici 15 % d’attaques en plus dans le même temps. L’intervalle entre deux attaques diminue un peu moins, car il est égal à l’intervalle de base divisé par 1,15. Les autres bonus de vitesse d’attaque fonctionnent aussi comme ça dans mes tests : les bonus de sources différentes s’additionnent, et l’intervalle est l’intervalle de base divisé par (1 + bonus total).

## Résultat 2 : les Ultimes arrivent plus tôt, grâce à l’énergie

Des attaques plus rapides donnent plus d’énergie, donc l’Ultime revient plus vite.

- **Thundercracker :** 22,0 secondes entre deux Ultimes sans le Noyau de Jambe, 19,2 secondes avec. C’est environ 15 % plus rapide, comme sa vitesse d’attaque : ses Ultimes plus rapides viennent donc des attaques en plus.
- **Skywarp :** presque aucune différence (environ 19,1 contre 18,8 secondes). Environ 5,8 secondes de chaque cycle sont son Ultime elle-même, pendant laquelle il n’attaque pas et ne gagne pas d’énergie, et l’Accélération ne raccourcit pas cette partie. Je n’ai eu qu’un seul cycle complet sans le Noyau de Jambe, donc à prendre avec prudence.

## Résultat 3 : les animations des Ultimes et des aptitudes d’Ouverture ne sont pas plus rapides

L’Accélération n’accélère pas les animations :

- **Ouverture de Thundercracker (Vague de chaleur) :** le premier chiffre de dégâts apparaît environ 0,45 seconde après le début du chrono dans les deux essais.
- **Ultime de Thundercracker :** environ 1,7 seconde d’animation dans les deux essais.
- **Ultime de Skywarp :** environ 5,8 secondes entre son lancement et l’attaque normale suivante dans les deux essais.

## Et les temps de recharge ?

C’est la partie que je n’ai pas pu confirmer complètement. L’aptitude en Boucle la plus facile à repérer est la Bombe à retardement de Thundercracker, quand il lance trois orbes rouges. Deux indices suggèrent que l’Accélération la rend aussi plus rapide :

- **Première Bombe à retardement du combat :** 6,2 secondes sans le Noyau de Jambe, 5,1 secondes avec. Environ 20 % plus tôt.
- **Plus court intervalle entre deux Bombes à retardement :** 13,9 secondes sans, 12,1 à 12,3 secondes avec. Environ 13 % plus rapide.

Mais il n’y avait que quelques lancements bien visibles. Les aptitudes du boss couvrent l’écran, et son Silence ainsi que l’Ultime de Thundercracker peuvent retarder un lancement, donc certains intervalles étaient bien plus longs. Cela correspond à la description chinoise, mais je voudrais un test plus propre avant de dire que c’est prouvé.

## À retenir

- **L’Accélération augmente vraiment la vitesse d’attaque.** 30 points ont donné environ +15 % à Thundercracker comme à Skywarp. Je ne sais pas encore si chaque point vaut autant, donc ne supposez pas que 60 donnent exactement +30 %.
- **Les Bots qui comptent sur leurs attaques normales y gagnent le plus.** Plus d’attaques, c’est plus de dégâts, plus d’effets à l’impact et plus d’énergie, donc des Ultimes plus tôt.
- **L’Accélération n’accélère pas les animations**, donc les Bots dont l’Ultime dure longtemps (comme Skywarp) en profitent moins de ce côté.
- **Les temps de recharge sont probablement réduits aussi**, dans des proportions proches, mais cela demande encore un test plus propre.
