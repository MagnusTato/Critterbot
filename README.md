### Concept de CritterBot

CritterBot est un bot de combat de mascottes basé sur la vision par ordinateur. Voici comment il fonctionne :

## 1. Les Services (Outils Utilitaires)

Les classes de services (VisionService et InputService) sont des Singletons. Elles contiennent toutes les fonctions outils du programme :

VisionService : Sert à "voir". Il capture l'écran et utilise OpenCV pour chercher des images ou des couleurs.

InputService : Sert à "agir". Il simule les clics de souris et les pressions sur les touches du clavier.

## 2. La Boucle de Contrôle

Le programme tourne en boucle infinie. À chaque tour, il parcourt une liste d'états classés par priorité (Mort, Combat, Navigation, etc.). Il interroge chaque état pour savoir s'il doit s'activer.

## 3. Les States

Chaque état est divisé en deux fonctions distinctes :

onIdentify : Cette fonction regarde l'écran et retourne un booléen (Vrai ou Faux). Son unique but est de répondre à la question : "Est-ce que je suis dans cette situation ?" (ex: "Est-ce que l'interface de combat est affichée ?").

onExecute : Cet  `222ww2              te fonction n'est lancée que si onIdentify a répondu "Vrai". Elle exécute l'action automatique associée (ex: appuyer sur '1' pour attaquer ou déplacer le personnage).