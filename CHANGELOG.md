# Changelog

## [0.49.0](https://github.com/IA-Generative/Muffin/compare/v0.48.0...v0.49.0) (2026-12-05)


### Features

* **sync:** synchroniser Open WebUI sans perte, étendre le MCP, lire avec Maboulangerie ([#608](https://github.com/IA-Generative/Muffin/issues/608)) ([04dfb5d](https://github.com/IA-Generative/Muffin/commit/04dfb5d3db02cf72ea3165830b56cf9b177087a9))

## [0.49.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.48.0...v0.49.0-rc) (2026-12-05)


### Features

* **backend:** ajouter les rôles admin et user avec leurs tables ([a18e28a](https://github.com/IA-Generative/Muffin/commit/a18e28a870569ffdb24f55fb7cf88dd17f76a53e))
* **backend:** imbriquer les groupes, un partage atteint les groupes dessous ([12b42c1](https://github.com/IA-Generative/Muffin/commit/12b42c1e245977368406bc10a8a364b0d41e4ea1))
* **groupes:** ne plus lire les groupes du token Keycloak, seulement ceux de Muffin ([ae5ffcd](https://github.com/IA-Generative/Muffin/commit/ae5ffcda67d453bbca334dcb5202a38a48c57082))
* **mcp:** outil ask, contexte, restriction à des fichiers et ids d'Open WebUI ([5b47a53](https://github.com/IA-Generative/Muffin/commit/5b47a530a9635f7217eb2c31cf2d5549189b92e0))
* **mcp:** outils list_collections, list_documents et read_document ([cac1276](https://github.com/IA-Generative/Muffin/commit/cac1276a0cff2e4790e504b94234611657b655ed))
* **ocr:** lire le texte des pages scannées avec le service OCR de Maboulangerie ([aab8569](https://github.com/IA-Generative/Muffin/commit/aab85690d5f5d218f2a6abf81491ef22061bb4bb)), closes [#580](https://github.com/IA-Generative/Muffin/issues/580)
* **ocr:** pas de repli local quand Maboulangerie lit les pages ([08455c9](https://github.com/IA-Generative/Muffin/commit/08455c9def2671b146272b73ce9a26d10367de86)), closes [#580](https://github.com/IA-Generative/Muffin/issues/580)
* **sync:** adopter les groupes copiés et changer le propriétaire d'une collection copiée ([ec0f78b](https://github.com/IA-Generative/Muffin/commit/ec0f78b41d67d9b2790f4f528a13699f2853c308))
* **sync:** copier le propriétaire, le parent et les membres sans sujet des groupes ([56cadad](https://github.com/IA-Generative/Muffin/commit/56cadad7ee067bf90ee161ab0e0ec3fce4b75e99))
* **sync:** garder les bases et fichiers d'Open WebUI en entier, avec leurs dates ([d3ac13d](https://github.com/IA-Generative/Muffin/commit/d3ac13d7e6e28417a7a666be21e51657ee630b70))
* **sync:** inviter par e-mail les lecteurs sans sujet et garder ce qui n'est pas copié ([95aca90](https://github.com/IA-Generative/Muffin/commit/95aca90bbba0447013c9fcc87cdad2a117d3b5c8))
* **worker:** décrire les images avec le service Vlm de Maboulangerie, supprimer le pod vision ([ce813c5](https://github.com/IA-Generative/Muffin/commit/ce813c54c1e56d3f4723001bc9d62a494c970821)), closes [#582](https://github.com/IA-Generative/Muffin/issues/582)
* **worker:** lire les tableaux avec Maboulangerie et supprimer le pod table ([a1d5795](https://github.com/IA-Generative/Muffin/commit/a1d5795c096323c9ae58da145477191b1a948745)), closes [#582](https://github.com/IA-Generative/Muffin/issues/582)
* **worker:** retirer le mode tesseract, Maboulangerie lit seule les pages scannées ([a0e0da7](https://github.com/IA-Generative/Muffin/commit/a0e0da73da8f9edfc89273581e37475eb4c3a357)), closes [#582](https://github.com/IA-Generative/Muffin/issues/582)
* **worker:** supprimer les pods layout et ocr, Maboulangerie lit seule les pages ([ccba922](https://github.com/IA-Generative/Muffin/commit/ccba922a731ad3525b07f3eb6993f8ba58b90a55)), closes [#582](https://github.com/IA-Generative/Muffin/issues/582)
* **worker:** worker léger qui appelle Maboulangerie à la place du pod layout ([5148533](https://github.com/IA-Generative/Muffin/commit/51485336d69288c21b27fbbfd424f373af3da321)), closes [#582](https://github.com/IA-Generative/Muffin/issues/582)

## [0.48.0](https://github.com/IA-Generative/Muffin/compare/v0.47.0...v0.48.0) (2026-11-04)


### Features

* **agent:** choisir le modèle selon la difficulté de la demande en mode Auto ([61fe74f](https://github.com/IA-Generative/Muffin/commit/61fe74fd38ce6e36bbfe51e0304d8ceb930eddc3))
* **front:** page admin des modèles et choix Auto dans le sélecteur du chat ([a34d575](https://github.com/IA-Generative/Muffin/commit/a34d5758108ea9139aa84389cfb05d19b41b34a2))


### Bug Fixes

* **front:** afficher l'erreur de chargement dans le sélecteur de modèle ([751d670](https://github.com/IA-Generative/Muffin/commit/751d670e8f19847c50fd40277569ea3c039127ae))
* **migrations:** fusionner les deux têtes de dev dans la migration du mode Auto ([9b4b14b](https://github.com/IA-Generative/Muffin/commit/9b4b14b5291f8d256113038aa69a5d6f586a1fd0))

## [0.48.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.47.0...v0.48.0-rc) (2026-11-04)


### Features

* **agent:** choisir le modèle selon la difficulté de la demande en mode Auto ([71cb96e](https://github.com/IA-Generative/Muffin/commit/71cb96e19ea335088452335c1ce81daa9295b303))
* **front:** page admin des modèles et choix Auto dans le sélecteur du chat ([310a6a1](https://github.com/IA-Generative/Muffin/commit/310a6a1a2e81cb605eadbefb83bf874784feaf90))


### Bug Fixes

* **front:** afficher l'erreur de chargement dans le sélecteur de modèle ([fc1c919](https://github.com/IA-Generative/Muffin/commit/fc1c9193e3fb6cd8b7c6f23e24f7979cd02d89c4))
* **migrations:** fusionner les deux têtes de dev dans la migration du mode Auto ([68c90ba](https://github.com/IA-Generative/Muffin/commit/68c90ba096d3703937a77d1417767fe1a6a844f4))

## [0.47.0](https://github.com/IA-Generative/Muffin/compare/v0.46.0...v0.47.0) (2026-11-02)


### Features

* **agent:** consulter un agent A2A par consult_agent ([e20ac4e](https://github.com/IA-Generative/Muffin/commit/e20ac4eec77ad0f03b2d89eab3cb3c68dd39c722))
* **assistants:** exposer un assistant comme modèle OpenAI et comme agent A2A ([f0beb72](https://github.com/IA-Generative/Muffin/commit/f0beb7235c36ee18586b0d93679ffe79e6256a19))
* **front:** afficher la consultation d'un agent dans le chat et les sources ([b148fe3](https://github.com/IA-Generative/Muffin/commit/b148fe362cbe9ec52d62e47991ba3d4bc1224a18))
* **front:** choisir MCP ou A2A à l'ajout d'un serveur d'outils ([0c557b3](https://github.com/IA-Generative/Muffin/commit/0c557b3b3cc024df345a6a1026a4ce063f585fad))
* **outils:** importer un agent A2A comme un serveur d'outils ([02878ed](https://github.com/IA-Generative/Muffin/commit/02878edd58c42f2f45cd4b01573b1905417f86d1))

## [0.47.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.46.0...v0.47.0-rc) (2026-11-02)


### Features

* **agent:** consulter un agent A2A par consult_agent ([1f427af](https://github.com/IA-Generative/Muffin/commit/1f427af2a29a35a618970d0e8c20abc5ea11d05f))
* **assistants:** exposer un assistant comme modèle OpenAI et comme agent A2A ([f68731c](https://github.com/IA-Generative/Muffin/commit/f68731cacf5bb76f44749c1cc3b49571e13c7a82))
* **front:** afficher la consultation d'un agent dans le chat et les sources ([dd8f1e1](https://github.com/IA-Generative/Muffin/commit/dd8f1e1e152b450e884c7ed43f418c0314582eb7))
* **front:** choisir MCP ou A2A à l'ajout d'un serveur d'outils ([87a7313](https://github.com/IA-Generative/Muffin/commit/87a73130fc3c93a7eabcef00561570b17cd9bd17))
* **outils:** importer un agent A2A comme un serveur d'outils ([cc633bd](https://github.com/IA-Generative/Muffin/commit/cc633bda71e5e32a807b098f55a950efc1248929))

## [0.46.0](https://github.com/IA-Generative/Muffin/compare/v0.45.0...v0.46.0) (2026-11-02)


### Features

* **mémoire:** collections habituelles en tête du sélecteur ([#286](https://github.com/IA-Generative/Muffin/issues/286)) ([1826177](https://github.com/IA-Generative/Muffin/commit/18261776216a11ab1127fed29ed9862f59b27ded))
* **mémoire:** collections habituelles, a priori du routage ([#286](https://github.com/IA-Generative/Muffin/issues/286)) ([b1257d0](https://github.com/IA-Generative/Muffin/commit/b1257d0d9dfaf07e2ad05ffca24956cd002dc553))
* **voix:** enregistreur de dictée, lecture par le serveur et page d'administration ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([cc5ba8b](https://github.com/IA-Generative/Muffin/commit/cc5ba8b365f00a3898f88038aeb73ba4b605dfee))
* **voix:** pod facultatif worker/tts, synthèse Kitten TTS 2 compatible OpenAI ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([3663faa](https://github.com/IA-Generative/Muffin/commit/3663faa4c4a82a19637eef16b19eb0ffee0da3af))
* **voix:** transcription et lecture à voix haute par un service compatible OpenAI ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([8c60a3b](https://github.com/IA-Generative/Muffin/commit/8c60a3b48e24fb8e0b9688977a2a53c10f2db052))

## [0.46.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.45.0...v0.46.0-rc) (2026-11-02)


### Features

* **mémoire:** collections habituelles en tête du sélecteur ([#286](https://github.com/IA-Generative/Muffin/issues/286)) ([4a8ed13](https://github.com/IA-Generative/Muffin/commit/4a8ed13eea9b803e71bf8e03a7ac87434d87ae6b))
* **mémoire:** collections habituelles, a priori du routage ([#286](https://github.com/IA-Generative/Muffin/issues/286)) ([6b77642](https://github.com/IA-Generative/Muffin/commit/6b776420b298964515f319d6b32ee5aa44b48465))
* **voix:** enregistreur de dictée, lecture par le serveur et page d'administration ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([c78fa79](https://github.com/IA-Generative/Muffin/commit/c78fa7933b0a8ed3248ca1b84eda724354b3cba9))
* **voix:** pod facultatif worker/tts, synthèse Kitten TTS 2 compatible OpenAI ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([e9d0246](https://github.com/IA-Generative/Muffin/commit/e9d024694e5a7c7defe68f32bcc617abc9eb9509))
* **voix:** transcription et lecture à voix haute par un service compatible OpenAI ([#517](https://github.com/IA-Generative/Muffin/issues/517)) ([76a29fc](https://github.com/IA-Generative/Muffin/commit/76a29fc588c982662741058ec02816fb119f7266))

## [0.45.0](https://github.com/IA-Generative/Muffin/compare/v0.44.0...v0.45.0) (2026-11-01)


### Features

* **mémoire:** apprendre le style des réponses depuis les 👍/👎 ([#285](https://github.com/IA-Generative/Muffin/issues/285)) ([07e360c](https://github.com/IA-Generative/Muffin/commit/07e360cdf117a66cecd21263532432ed22cd903f))

## [0.45.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.44.0...v0.45.0-rc) (2026-11-01)


### Features

* **mémoire:** apprendre le style des réponses depuis les 👍/👎 ([#285](https://github.com/IA-Generative/Muffin/issues/285)) ([a923cf6](https://github.com/IA-Generative/Muffin/commit/a923cf62721b785eae48d2afd82309e91924e71c))

## [0.44.0](https://github.com/IA-Generative/Muffin/compare/v0.43.0...v0.44.0) (2026-11-01)


### Features

* **garde-fous:** contrôler la saisie avant l'agent, règles, modèle ou service HTTP ([#516](https://github.com/IA-Generative/Muffin/issues/516)) ([9bd8bc1](https://github.com/IA-Generative/Muffin/commit/9bd8bc103770a5ec4a047e3229e2cb1c5724d533))
* **garde-fous:** page d'administration et indication dans le chat ([#516](https://github.com/IA-Generative/Muffin/issues/516)) ([a2412d4](https://github.com/IA-Generative/Muffin/commit/a2412d4ca71ab6cd10028fe53df4eba69b3be745))
* **mémoire:** mémoire utilisateur, injection dans les réponses et commandes du chat ([#282](https://github.com/IA-Generative/Muffin/issues/282), [#284](https://github.com/IA-Generative/Muffin/issues/284)) ([67fac1d](https://github.com/IA-Generative/Muffin/commit/67fac1d03d30e8042986fd277275160276ae37d0))
* **mémoire:** page « Ma mémoire », interrupteur du chat et mention sur les réponses ([#283](https://github.com/IA-Generative/Muffin/issues/283)) ([9e5a1a7](https://github.com/IA-Generative/Muffin/commit/9e5a1a701e87f5d1a3d087c642cbc863af7a6911))
* **routines:** activées par défaut, compteur de notifications relevé toutes les heures ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([f5ef0d4](https://github.com/IA-Generative/Muffin/commit/f5ef0d49c71f0c3680ef96ced486be3a2088e466))
* **routines:** page Routines, cloche de notifications et réglages d'administration ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([361fae1](https://github.com/IA-Generative/Muffin/commit/361fae148caf557b5c7e7252394c0eca8862840d))
* **routines:** routines de l'agent et centre de notifications, côté serveur ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([c194059](https://github.com/IA-Generative/Muffin/commit/c19405912239b4e0f3ffc5808d81cd9b2558ee78))

## [0.44.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.44.0-rc.1...v0.44.0-rc.2) (2026-11-01)


### Features

* **mémoire:** mémoire utilisateur, injection dans les réponses et commandes du chat ([#282](https://github.com/IA-Generative/Muffin/issues/282), [#284](https://github.com/IA-Generative/Muffin/issues/284)) ([3a13843](https://github.com/IA-Generative/Muffin/commit/3a13843fe3bcb159740210b7f0a692df13380080))
* **mémoire:** page « Ma mémoire », interrupteur du chat et mention sur les réponses ([#283](https://github.com/IA-Generative/Muffin/issues/283)) ([1b87497](https://github.com/IA-Generative/Muffin/commit/1b874971f367c721c8aa13755de80678a3a91b73))

## [0.44.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.44.0-rc...v0.44.0-rc.1) (2026-11-01)


### Features

* **garde-fous:** contrôler la saisie avant l'agent, règles, modèle ou service HTTP ([#516](https://github.com/IA-Generative/Muffin/issues/516)) ([cd1ef7d](https://github.com/IA-Generative/Muffin/commit/cd1ef7d796df6f6a3dccf82bc3ef4d281a57fab8))
* **garde-fous:** page d'administration et indication dans le chat ([#516](https://github.com/IA-Generative/Muffin/issues/516)) ([4f06516](https://github.com/IA-Generative/Muffin/commit/4f06516dbefebc82c8657ec4a94ef8b26bcf9b87))

## [0.44.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.43.0...v0.44.0-rc) (2026-11-01)


### Features

* **routines:** activées par défaut, compteur de notifications relevé toutes les heures ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([d2ac666](https://github.com/IA-Generative/Muffin/commit/d2ac666670b047c9e081f6d7078be8ffd1d3316a))
* **routines:** page Routines, cloche de notifications et réglages d'administration ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([5e51e92](https://github.com/IA-Generative/Muffin/commit/5e51e926df2bc59b4efe939fa53590fa70f182a3))
* **routines:** routines de l'agent et centre de notifications, côté serveur ([#524](https://github.com/IA-Generative/Muffin/issues/524)) ([88fdc0d](https://github.com/IA-Generative/Muffin/commit/88fdc0d24da88bfe28543d5b912ea8ed3b10ebf0))

## [0.43.0](https://github.com/IA-Generative/Muffin/compare/v0.42.0...v0.43.0) (2026-11-01)


### Features

* **chat:** joindre des images à un message, lues par un modèle de vision ([#512](https://github.com/IA-Generative/Muffin/issues/512)) ([5991df4](https://github.com/IA-Generative/Muffin/commit/5991df49d9821b1363cfbd946112f6e169794350))
* **frontend:** afficher les images que l'assistant a générées pendant sa réponse ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([0adf31d](https://github.com/IA-Generative/Muffin/commit/0adf31db0e9e63d71c7ca55bda19126fa8777ad5))
* **frontend:** joindre des images à un message, par bouton, collage ou glisser-déposer ([#512](https://github.com/IA-Generative/Muffin/issues/512)) ([9e61eed](https://github.com/IA-Generative/Muffin/commit/9e61eed7c533c7605bf92b4deb9c6ab1a4280bec))
* **frontend:** mode Image du composeur, affichage et réglages d'administration ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([c0bf762](https://github.com/IA-Generative/Muffin/commit/c0bf76242d5e931c319871b6dfbd028a9afa06ef))
* **images:** génération d'images dans le chat via une API compatible OpenAI ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([9b896f7](https://github.com/IA-Generative/Muffin/commit/9b896f7acedd184650c79bdade644e87c66c54ae))
* **images:** l'assistant génère une image de lui-même avec l'outil generer_image ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([e84a77d](https://github.com/IA-Generative/Muffin/commit/e84a77d30478d2e5d739bbe5b5497be07c04a01b))
* **images:** retouche d'image par le mode Image et par l'outil retoucher_image ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([8d13f2f](https://github.com/IA-Generative/Muffin/commit/8d13f2f11d29e574d456dad69c3b045c59bf9f2a))
* **images:** retouche depuis le mode Image et modèle de retouche en administration ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([1c04f66](https://github.com/IA-Generative/Muffin/commit/1c04f6698e2134205a4d7edb64cebcf8d91c276f))

## [0.43.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.42.0...v0.43.0-rc) (2026-11-01)


### Features

* **chat:** joindre des images à un message, lues par un modèle de vision ([#512](https://github.com/IA-Generative/Muffin/issues/512)) ([177ac70](https://github.com/IA-Generative/Muffin/commit/177ac70760f268f3122fb733c606a57866bf687b))
* **frontend:** afficher les images que l'assistant a générées pendant sa réponse ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([cb2cc39](https://github.com/IA-Generative/Muffin/commit/cb2cc395fe5e954ebccb339debb323f2940241a9))
* **frontend:** joindre des images à un message, par bouton, collage ou glisser-déposer ([#512](https://github.com/IA-Generative/Muffin/issues/512)) ([8c64ebb](https://github.com/IA-Generative/Muffin/commit/8c64ebb28335a7636aabb3e13aebcb8124de8e77))
* **frontend:** mode Image du composeur, affichage et réglages d'administration ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([27f6eb6](https://github.com/IA-Generative/Muffin/commit/27f6eb6d793eb6e17caa15f31e7f9e8c8451b614))
* **images:** génération d'images dans le chat via une API compatible OpenAI ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([e8b4046](https://github.com/IA-Generative/Muffin/commit/e8b4046b5d4bc5939a53abc8bf8da7baa6295923))
* **images:** l'assistant génère une image de lui-même avec l'outil generer_image ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([9593c44](https://github.com/IA-Generative/Muffin/commit/9593c441b410c6a7979a1afc49fb4f2e489cb5e5))
* **images:** retouche d'image par le mode Image et par l'outil retoucher_image ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([8970c2d](https://github.com/IA-Generative/Muffin/commit/8970c2d4ea3855c914468c1327d7eb6743a75abb))
* **images:** retouche depuis le mode Image et modèle de retouche en administration ([#518](https://github.com/IA-Generative/Muffin/issues/518)) ([82d3aa3](https://github.com/IA-Generative/Muffin/commit/82d3aa34d568b8190d06471af4f9e1a39f4e3916))

## [0.42.0](https://github.com/IA-Generative/Muffin/compare/v0.41.0...v0.42.0) (2026-11-01)


### Features

* **agent:** consignes, portée et outils d'un assistant sur le même graphe ([36cd1db](https://github.com/IA-Generative/Muffin/commit/36cd1db4387e5964550b71b931bc855a76ef5d71))
* **agent:** le planificateur peut appeler un outil, sans appel de plus ([925cf4d](https://github.com/IA-Generative/Muffin/commit/925cf4db84a4fe3a5e1ceca04c5dd506c11903c2))
* **agent:** une requête du plan peut être confiée à un assistant consulté ([77372f5](https://github.com/IA-Generative/Muffin/commit/77372f5ec4986fc60f691ae820edebd1421308e8))
* **assistants:** assistants partageables comme les collections ([947a0d5](https://github.com/IA-Generative/Muffin/commit/947a0d5ab353b00ad72a8487928c7dc8eaede6b4))
* **assistants:** recherche, suggestion et consultation d'autres assistants ([38cd0cc](https://github.com/IA-Generative/Muffin/commit/38cd0ccd48cd7c94d4a87692c478e02f73f1d5fb))
* **frontend:** chercher un outil par ce qu'il fait ([#530](https://github.com/IA-Generative/Muffin/issues/530)) ([a8441c7](https://github.com/IA-Generative/Muffin/commit/a8441c76d833613d8fb0cb419d2d53087c68a5bb))
* **frontend:** page des assistants et sélecteur dans le chat ([#514](https://github.com/IA-Generative/Muffin/issues/514)) ([f375cf4](https://github.com/IA-Generative/Muffin/commit/f375cf475af0777371d51ef7efce0176989b0603))
* **frontend:** page des outils, serveurs MCP et menu des outils du chat ([#343](https://github.com/IA-Generative/Muffin/issues/343)) ([91804bc](https://github.com/IA-Generative/Muffin/commit/91804bc55a5836a41c0e695b94711f77d0817b27))
* **frontend:** recherche d'assistants et réglage de la consultation ([#531](https://github.com/IA-Generative/Muffin/issues/531)) ([079cac1](https://github.com/IA-Generative/Muffin/commit/079cac1adb1a3fb42eba757745f4b84b89bf3214))
* **search:** index hybride des assistants et cache de l'embedding d'une question ([57e45f5](https://github.com/IA-Generative/Muffin/commit/57e45f5c123fe640b6a1aaaeda3ad44a915384a8))
* **search:** recherche hybride des outils par leur description ([#530](https://github.com/IA-Generative/Muffin/issues/530)) ([8817dad](https://github.com/IA-Generative/Muffin/commit/8817dadb0ff7738977ba26b998af292dca881d61))
* **tools:** l'accord de la personne pour les outils qui modifient des données ([#343](https://github.com/IA-Generative/Muffin/issues/343)) ([dc61f97](https://github.com/IA-Generative/Muffin/commit/dc61f97dcf46b21d75ded7c7655f83fd8f103747))
* **tools:** serveurs MCP d'utilisateurs et catalogue interne d'outils ([bbe0ac3](https://github.com/IA-Generative/Muffin/commit/bbe0ac30b38592a79766f6432582defc158e23e1))


### Bug Fixes

* **frontend:** mise en page du partage et des outils d'un assistant, captures ([#514](https://github.com/IA-Generative/Muffin/issues/514)) ([4c810e5](https://github.com/IA-Generative/Muffin/commit/4c810e5049cb90c24bd26dce3de900c9b9ac62e3))

## [0.42.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.42.0-rc...v0.42.0-rc.1) (2026-11-01)


### Features

* **agent:** le planificateur peut appeler un outil, sans appel de plus ([cfd302d](https://github.com/IA-Generative/Muffin/commit/cfd302d9b5a84e162c64954d5cccad261951a2c4))
* **agent:** une requête du plan peut être confiée à un assistant consulté ([5106475](https://github.com/IA-Generative/Muffin/commit/510647554e4dffae08f3188bc65290f782732b86))
* **assistants:** recherche, suggestion et consultation d'autres assistants ([a8e3329](https://github.com/IA-Generative/Muffin/commit/a8e332925fe66a986fe0873ad7a659590abae350))
* **frontend:** chercher un outil par ce qu'il fait ([#530](https://github.com/IA-Generative/Muffin/issues/530)) ([b7350ee](https://github.com/IA-Generative/Muffin/commit/b7350ee05645ddb8acc3810d48e8ff5867f76a34))
* **frontend:** page des outils, serveurs MCP et menu des outils du chat ([#343](https://github.com/IA-Generative/Muffin/issues/343)) ([757760d](https://github.com/IA-Generative/Muffin/commit/757760de3ada8be8f0eeb9733b9e146a2bc4456c))
* **frontend:** recherche d'assistants et réglage de la consultation ([#531](https://github.com/IA-Generative/Muffin/issues/531)) ([82f7a9c](https://github.com/IA-Generative/Muffin/commit/82f7a9cf3edb4e3369f2b25aae43bc77d45cd75e))
* **search:** index hybride des assistants et cache de l'embedding d'une question ([8dfbc2b](https://github.com/IA-Generative/Muffin/commit/8dfbc2b701450816d2c5230d0aee085b1da7478e))
* **search:** recherche hybride des outils par leur description ([#530](https://github.com/IA-Generative/Muffin/issues/530)) ([2aa35c7](https://github.com/IA-Generative/Muffin/commit/2aa35c768fca4681a38691f370916e88bd37ea77))
* **tools:** l'accord de la personne pour les outils qui modifient des données ([#343](https://github.com/IA-Generative/Muffin/issues/343)) ([bed56ec](https://github.com/IA-Generative/Muffin/commit/bed56ec442d9c92cc095aa989788ac1239ffe625))
* **tools:** serveurs MCP d'utilisateurs et catalogue interne d'outils ([da3ff01](https://github.com/IA-Generative/Muffin/commit/da3ff010f187b786e4560dc5bc5636d13467afc0))

## [0.42.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.41.0...v0.42.0-rc) (2026-11-01)


### Features

* **agent:** consignes, portée et outils d'un assistant sur le même graphe ([d44120b](https://github.com/IA-Generative/Muffin/commit/d44120b9d0d0e0d4ca82fed1f7ef533c4605f609))
* **assistants:** assistants partageables comme les collections ([81d5eda](https://github.com/IA-Generative/Muffin/commit/81d5eda4aa45975f4f8285a42ee777ff04c02843))
* **frontend:** page des assistants et sélecteur dans le chat ([#514](https://github.com/IA-Generative/Muffin/issues/514)) ([2020d12](https://github.com/IA-Generative/Muffin/commit/2020d123e6a8ca83c036715c69ecb77c7bc90aec))


### Bug Fixes

* **frontend:** mise en page du partage et des outils d'un assistant, captures ([#514](https://github.com/IA-Generative/Muffin/issues/514)) ([1e9b559](https://github.com/IA-Generative/Muffin/commit/1e9b5590593c6a2e5d423e7e3b2b06adb4fd5364))

## [0.41.0](https://github.com/IA-Generative/Muffin/compare/v0.40.1...v0.41.0) (2026-11-01)


### Features

* **admin:** état des secrets et rewrap après rotation de la clé ([c38f6d3](https://github.com/IA-Generative/Muffin/commit/c38f6d3891fe457945de3f1895352ddc56e25335)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)
* **api:** exposer une API compatible OpenAI sous /v1 (modèles, chat, flux) ([25530e6](https://github.com/IA-Generative/Muffin/commit/25530e63276749864c7bee0e4274b89825130a6c))
* **backend:** créer, lister et révoquer ses clés d'API ([d2eea0b](https://github.com/IA-Generative/Muffin/commit/d2eea0b7c83802f944f89b95c4d37a69a309028c))
* **backend:** publier étapes, réponse et statut d'un run dans un flux Redis ([2518291](https://github.com/IA-Generative/Muffin/commit/25182918a6303cbf55af25b449425b157e54ab1b)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **backend:** rechercher dans les conversations de l'utilisateur ([388506a](https://github.com/IA-Generative/Muffin/commit/388506a5807fc6d99cd37f33314924c7fd530f52)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **backend:** suivre un run en direct par SSE (GET /runs/{id}/stream) ([30f5758](https://github.com/IA-Generative/Muffin/commit/30f57588818bb2e84d046aa0799bb9049e2f5d93)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **collections:** réglage du reclassement des résultats par collection ([#511](https://github.com/IA-Generative/Muffin/issues/511)) ([27281c3](https://github.com/IA-Generative/Muffin/commit/27281c3900fc58506fccc16fc6bcca6467bbb201))
* **db:** marquer les conversations créées par l'API et les purger ([ce2d611](https://github.com/IA-Generative/Muffin/commit/ce2d611ad119273982ee19dbfea2cfda207a9f8c))
* **db:** mots des messages et configuration française sans accents pour la recherche ([1d5fcfa](https://github.com/IA-Generative/Muffin/commit/1d5fcfa132fa4db73c9f254f3af6d62c649f602f)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **db:** stocker les secrets chiffrés, liés à leur ligne, avec rewrap ([ea76a56](https://github.com/IA-Generative/Muffin/commit/ea76a56589ec67a8f59f93ef05c50be722350753)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)
* **db:** table des clés d'API, seul le condensat est gardé ([f0a656c](https://github.com/IA-Generative/Muffin/commit/f0a656ce7b4094e0de746c9a2abf30fea2968cc7))
* **documents:** route qui renvoie le fichier d'origine d'un document ([df64221](https://github.com/IA-Generative/Muffin/commit/df6422107b677b44e726576b09aff41e5c4b42a2))
* **frontend:** case du reclassement dans les réglages d'une collection ([#511](https://github.com/IA-Generative/Muffin/issues/511)) ([989e091](https://github.com/IA-Generative/Muffin/commit/989e091528fbc747e6046c61ac3ac6eef7df012d))
* **frontend:** champ de recherche des conversations et accès au message trouvé ([592ffac](https://github.com/IA-Generative/Muffin/commit/592ffac15061c51e9d185390b39f4f3573aacf6a)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **frontend:** liens du fichier d'un document et saisie d'un numéro de page ([e31dc5d](https://github.com/IA-Generative/Muffin/commit/e31dc5de8bf07d0419fa17e1cc8f137298a5b2e6))
* **frontend:** page des clés d'API dans le menu utilisateur ([fdb3593](https://github.com/IA-Generative/Muffin/commit/fdb3593c9393ebd7e605e858a0f8ea226aaf7090))
* **frontend:** suivre un run par le flux, repli sur l'interrogation ([f6d809e](https://github.com/IA-Generative/Muffin/commit/f6d809e5cf2fcdf6e0afebe71164e9155b35882b)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **frontend:** télécharger le fichier, l'ouvrir à la page, parcourir toutes les pages ([5ab8190](https://github.com/IA-Generative/Muffin/commit/5ab819068106079d1ade6675f76a06c9d22e5e55))
* **mcp:** appeler le serveur MCP avec une clé d'API (portée search) ([cd05077](https://github.com/IA-Generative/Muffin/commit/cd050773475a79ea8a0ae13d7b9b4fbce19cf5e9))
* **search:** reclasser les passages avec un service /rerank, cosinus conservé ([0b69c9c](https://github.com/IA-Generative/Muffin/commit/0b69c9c881d3db471e560004ab03405fe5650997))
* **security:** format, checksum et hachage HMAC des clés d'API personnelles ([028168b](https://github.com/IA-Generative/Muffin/commit/028168b76c45e85da02c205ffbff85f4cc5e9f93))
* **security:** fournisseurs de chiffrement des secrets, Vault Transit et jeu de clés local ([afa222d](https://github.com/IA-Generative/Muffin/commit/afa222de84443540cde996cd412409f5b9a04806)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)


### Bug Fixes

* **frontend:** le champ de page, le titre et le libellé du fichier restent lisibles ([86eed89](https://github.com/IA-Generative/Muffin/commit/86eed89295db05aae38f83bdb452ae7e41799731))

## [0.41.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.40.1...v0.41.0-rc) (2026-11-01)


### Features

* **admin:** état des secrets et rewrap après rotation de la clé ([fe526de](https://github.com/IA-Generative/Muffin/commit/fe526def26775b3e8ddca64f768c7e6f04e3cf74)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)
* **api:** exposer une API compatible OpenAI sous /v1 (modèles, chat, flux) ([0e729b3](https://github.com/IA-Generative/Muffin/commit/0e729b3f4ea25216e7fba6cade18c3538ad10b53))
* **backend:** créer, lister et révoquer ses clés d'API ([5c20beb](https://github.com/IA-Generative/Muffin/commit/5c20beb68405af1dc57f693954848ee57d866920))
* **backend:** publier étapes, réponse et statut d'un run dans un flux Redis ([8181295](https://github.com/IA-Generative/Muffin/commit/81812950db7891df4f7eb1a77b95e592cfdc1eae)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **backend:** rechercher dans les conversations de l'utilisateur ([836733c](https://github.com/IA-Generative/Muffin/commit/836733c75866eb1df5eb5c9b150441dc77330706)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **backend:** suivre un run en direct par SSE (GET /runs/{id}/stream) ([ed1765a](https://github.com/IA-Generative/Muffin/commit/ed1765ad5c50471ad4162c3d84eff896c770b7f9)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **collections:** réglage du reclassement des résultats par collection ([#511](https://github.com/IA-Generative/Muffin/issues/511)) ([20a5323](https://github.com/IA-Generative/Muffin/commit/20a5323586bc7f53a3fb742fadc65b4328afd03e))
* **db:** marquer les conversations créées par l'API et les purger ([70df186](https://github.com/IA-Generative/Muffin/commit/70df18664c21a5b93534e5c0dfa9320418390985))
* **db:** mots des messages et configuration française sans accents pour la recherche ([86eeb06](https://github.com/IA-Generative/Muffin/commit/86eeb06cd88a2ce5233e779bcbb9a636ead42249)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **db:** stocker les secrets chiffrés, liés à leur ligne, avec rewrap ([e9d880f](https://github.com/IA-Generative/Muffin/commit/e9d880f01364da154a191f20d13a7076e0b110c0)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)
* **db:** table des clés d'API, seul le condensat est gardé ([d90e027](https://github.com/IA-Generative/Muffin/commit/d90e02747fa23808a226bfc3cb6ef67b78c9341f))
* **documents:** route qui renvoie le fichier d'origine d'un document ([38b5cee](https://github.com/IA-Generative/Muffin/commit/38b5ceec759ba36e333a4e171856c10ec9379683))
* **frontend:** case du reclassement dans les réglages d'une collection ([#511](https://github.com/IA-Generative/Muffin/issues/511)) ([96614f4](https://github.com/IA-Generative/Muffin/commit/96614f4ca79555c8794372a70c62967e4550484d))
* **frontend:** champ de recherche des conversations et accès au message trouvé ([7e5bb87](https://github.com/IA-Generative/Muffin/commit/7e5bb87653655388f795c0e2e07bafb3d8542ff4)), closes [#509](https://github.com/IA-Generative/Muffin/issues/509)
* **frontend:** liens du fichier d'un document et saisie d'un numéro de page ([ed28114](https://github.com/IA-Generative/Muffin/commit/ed281140ebbfbe5964596fd09e3a05941ecbb24c))
* **frontend:** page des clés d'API dans le menu utilisateur ([f178ad1](https://github.com/IA-Generative/Muffin/commit/f178ad1bffe762c1bb375a95da1ab56fe8fcf11f))
* **frontend:** suivre un run par le flux, repli sur l'interrogation ([c813f14](https://github.com/IA-Generative/Muffin/commit/c813f14e230602e1890e9ea79619529b585f8d64)), closes [#510](https://github.com/IA-Generative/Muffin/issues/510)
* **frontend:** télécharger le fichier, l'ouvrir à la page, parcourir toutes les pages ([a8abeb0](https://github.com/IA-Generative/Muffin/commit/a8abeb0aee95e768bbd96da06286248b35096cdd))
* **mcp:** appeler le serveur MCP avec une clé d'API (portée search) ([ecaebfd](https://github.com/IA-Generative/Muffin/commit/ecaebfd21046d708f8421bd4c15c37ea34596f57))
* **search:** reclasser les passages avec un service /rerank, cosinus conservé ([593760e](https://github.com/IA-Generative/Muffin/commit/593760e2fbe289d9b6034360d25d0aacf4f405b6))
* **security:** format, checksum et hachage HMAC des clés d'API personnelles ([02ca049](https://github.com/IA-Generative/Muffin/commit/02ca0491c2895f3ebe34f30a789d6c656c236559))
* **security:** fournisseurs de chiffrement des secrets, Vault Transit et jeu de clés local ([9240222](https://github.com/IA-Generative/Muffin/commit/924022208fa2482211d8be10ecb76fe370080358)), closes [#521](https://github.com/IA-Generative/Muffin/issues/521)


### Bug Fixes

* **frontend:** le champ de page, le titre et le libellé du fichier restent lisibles ([f251c29](https://github.com/IA-Generative/Muffin/commit/f251c295c3268c7afaf4a9ecf4bff88abb593916))

## [0.40.1](https://github.com/IA-Generative/Muffin/compare/v0.40.0...v0.40.1) (2026-10-31)


### Bug Fixes

* **agent:** attendre l'enregistrement du résultat d'un run ([280fa5f](https://github.com/IA-Generative/Muffin/commit/280fa5fd6e2f5573d271bd3eb126c8d259014772))

## [0.40.0](https://github.com/IA-Generative/Muffin/compare/v0.39.0...v0.40.0) (2026-10-31)


### Features

* **agent:** agent into backend ([#499](https://github.com/IA-Generative/Muffin/issues/499)) ([28098a8](https://github.com/IA-Generative/Muffin/commit/28098a881ad7b40290accbe63ab3def5ea808173))

## [0.40.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.39.0...v0.40.0-rc) (2026-10-31)


### Features

* **agent:** les runs démarrent dans le backend avec le jeton de l'utilisateur ([03c89fa](https://github.com/IA-Generative/Muffin/commit/03c89fa055ffb1d3c57acd9ad78c0df704871a2d))
* **agent:** libellés de consommation du nouvel agent et étape propre au contrôle d'ancrage ([d8bb09a](https://github.com/IA-Generative/Muffin/commit/d8bb09afe8b2591c07e9a4866148326dacf754f6))
* **agent:** route qui enregistre le verdict du contrôle d'ancrage après la réponse ([24fe1b9](https://github.com/IA-Generative/Muffin/commit/24fe1b9103910dd6f82d5625f3d7751a35371b23))
* **agent:** un appel décide de tout, la recherche est du code, un appel écrit la réponse ([77fdde0](https://github.com/IA-Generative/Muffin/commit/77fdde06b9c95dbe4da9e5b4a88028712f36da61))
* **backend:** route interne listant les documents d'une collection ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([2c572f5](https://github.com/IA-Generative/Muffin/commit/2c572f5f99dc1d94fda45659c4002d3253fa1610))
* **description:** job qui demande la description des collections sans description ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([e27c4ff](https://github.com/IA-Generative/Muffin/commit/e27c4ff5e3ff39f577802375a903c2e965238f60))
* **description:** le propriétaire génère la description de sa collection ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([0b32618](https://github.com/IA-Generative/Muffin/commit/0b32618c031cb26fe7228a537e873ed04646a5a6))
* **description:** route interne des collections sans description ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([3a30102](https://github.com/IA-Generative/Muffin/commit/3a30102aa4e15d00517c2dfd98af7ec0cbd88728))
* **frontend:** bouton de description pour le propriétaire de la collection ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([f03bc03](https://github.com/IA-Generative/Muffin/commit/f03bc0392163ef64bd62b3df7b45326519f532ee))
* **frontend:** bouton pour générer la description d'une collection copiée ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([8a2537c](https://github.com/IA-Generative/Muffin/commit/8a2537c9b87adcc8357516950c249930bd6bdb86))
* **frontend:** chaque étape de la recherche s'affiche en direct dans le chat ([50ab336](https://github.com/IA-Generative/Muffin/commit/50ab336091ec99855d5f07455d0f59de6d898235))
* **frontend:** étapes du nouvel agent dans l'indicateur d'avancement ([90ba1e6](https://github.com/IA-Generative/Muffin/commit/90ba1e6bc6db8394271a120ede16f46a8907a090))
* **owui:** décrire une collection copiée d'après un échantillon de fichiers ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([faf4598](https://github.com/IA-Generative/Muffin/commit/faf4598fe9b48aee8ad9d49a6996e0a8faaab2f0))
* **owui:** route pour générer la description d'une collection copiée ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([f9a7ba4](https://github.com/IA-Generative/Muffin/commit/f9a7ba4b4b693bcc74e6d64cfe8ca634a82b82df))


### Bug Fixes

* **agent:** périodes relatives du time tool le 31 du mois ([db738d5](https://github.com/IA-Generative/Muffin/commit/db738d5a07db72a6e0c4b7821434c27d54909cbe))


### Code Refactoring

* **agent:** le code de l'agent passe de worker/agent_execution à backend/app/agent ([f5424d3](https://github.com/IA-Generative/Muffin/commit/f5424d31b9123c9385eb0450d2d6e83a45c5d093))
* **agent:** le graphe de l'agent est natif async, un nœud est une coroutine ([bc78c51](https://github.com/IA-Generative/Muffin/commit/bc78c512ac0450385fac5451d68e1b37830d70cc))
* **description:** la description d'une collection dans sa propre tâche ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([75f0404](https://github.com/IA-Generative/Muffin/commit/75f04043f73bcac260a2d5e163060b76607efc32))
* **owui:** la synchronisation ne demande plus la description ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([07065c0](https://github.com/IA-Generative/Muffin/commit/07065c0ba896785f760a46832669dba393ab9c64))


### Dependencies

* **backend:** dépendances de LangGraph pour l'agent ([e755268](https://github.com/IA-Generative/Muffin/commit/e755268a5d47af8f37a8939f06f26f36efabe072))

## [0.39.0](https://github.com/IA-Generative/Muffin/compare/v0.38.1...v0.39.0) (2026-10-30)


### Features

* **chart:** autoscaler KEDA par composant avec le bloc kedaAutoscaler ([db91605](https://github.com/IA-Generative/Muffin/commit/db916054ea663690ba6ad9f7ab3c342a86974351))


### Bug Fixes

* **chart:** déclarer le secret muffin-s3-readonly depuis Vault ([0491ee6](https://github.com/IA-Generative/Muffin/commit/0491ee62c554391312a7f64877fed267e4b90f2c))

## [0.38.1](https://github.com/IA-Generative/Muffin/compare/v0.38.0...v0.38.1) (2026-10-30)


### Bug Fixes

* **owui:** garder la clé S3 d'Open WebUI et ne pas supprimer ses fichiers ([ee0a999](https://github.com/IA-Generative/Muffin/commit/ee0a999be6d00f6011b70f27b079df5b039b9caf))

## [0.38.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.38.0...v0.38.1-rc) (2026-10-30)


### Bug Fixes

* **owui:** garder la clé S3 d'Open WebUI et ne pas supprimer ses fichiers ([29aab04](https://github.com/IA-Generative/Muffin/commit/29aab04aa025881058f821be172c9db996183230))

## [0.38.0](https://github.com/IA-Generative/Muffin/compare/v0.37.0...v0.38.0) (2026-10-30)


### Features

* **frontend:** page d'administration de la synchronisation avec Open WebUI ([#466](https://github.com/IA-Generative/Muffin/issues/466)) ([46e04c3](https://github.com/IA-Generative/Muffin/commit/46e04c39701a883ee11a5395cd96cd82b37458a2))
* **mcp:** serveur MCP avec les outils suggest_collections et search ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([1fb149f](https://github.com/IA-Generative/Muffin/commit/1fb149ff569e7ce6a774046a915fbe2b8d337dc3))
* **mcp:** un lien vers Muffin pour chaque source et chaque collection ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([97ada78](https://github.com/IA-Generative/Muffin/commit/97ada78464909f7dab2e145e6cae209f2b0fdfe5))
* **owui:** outil Open WebUI qui affiche les sources de Muffin dans son panneau ([#476](https://github.com/IA-Generative/Muffin/issues/476)) ([beed066](https://github.com/IA-Generative/Muffin/commit/beed0668edc5520930227f6e53c909aea9eb10b7))
* **search:** chercher dans tous les points d'une collection sans cascade ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([44be360](https://github.com/IA-Generative/Muffin/commit/44be3600a9f20cc8813bdbb74f6a1e0e5d76af96))
* **search:** identifiant du document dans le payload des points Qdrant ([#468](https://github.com/IA-Generative/Muffin/issues/468)) ([e50fa1e](https://github.com/IA-Generative/Muffin/commit/e50fa1e2edd5a933a47b88142b0072c84defd6fa))
* **sync:** contenu des collections copiées en lecture seule ([#464](https://github.com/IA-Generative/Muffin/issues/464)) ([1af7aec](https://github.com/IA-Generative/Muffin/commit/1af7aec9a3cdf01c93cc82633dea9b267e6b73c0))
* **sync:** garder le bilan des synchronisations avec Open WebUI ([#466](https://github.com/IA-Generative/Muffin/issues/466)) ([f6ec927](https://github.com/IA-Generative/Muffin/commit/f6ec9277783d79f76886eabba683c19d85a66fd1))
* **sync:** reprendre une collection copiée en réindexant son index ([#462](https://github.com/IA-Generative/Muffin/issues/462), [#463](https://github.com/IA-Generative/Muffin/issues/463)) ([2aae1d2](https://github.com/IA-Generative/Muffin/commit/2aae1d22a1f2d712f200b7ffa3f63ed7690159be))


### Dependencies

* **backend:** ajouter la bibliothèque MCP ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([acc979a](https://github.com/IA-Generative/Muffin/commit/acc979ad908c439c04495274c3e6411efaaecec0))

## [0.38.0-rc.3](https://github.com/IA-Generative/Muffin/compare/v0.38.0-rc.2...v0.38.0-rc.3) (2026-10-30)


### Features

* **owui:** outil Open WebUI qui affiche les sources de Muffin dans son panneau ([#476](https://github.com/IA-Generative/Muffin/issues/476)) ([83ac983](https://github.com/IA-Generative/Muffin/commit/83ac98350713e923172894876e6a8c7fdc5b4323))

## [0.38.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.38.0-rc.1...v0.38.0-rc.2) (2026-10-30)


### Features

* **frontend:** page d'administration de la synchronisation avec Open WebUI ([#466](https://github.com/IA-Generative/Muffin/issues/466)) ([3145b20](https://github.com/IA-Generative/Muffin/commit/3145b20f31de0e08f69b6316468a4ecdbcb013f9))
* **sync:** garder le bilan des synchronisations avec Open WebUI ([#466](https://github.com/IA-Generative/Muffin/issues/466)) ([6d0d73c](https://github.com/IA-Generative/Muffin/commit/6d0d73c952bf52f9a48ace5af2f4c1cc4736735f))

## [0.38.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.38.0-rc...v0.38.0-rc.1) (2026-10-30)


### Features

* **mcp:** serveur MCP avec les outils suggest_collections et search ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([c7ac957](https://github.com/IA-Generative/Muffin/commit/c7ac957679987ff44ddd997296a85b6eccf4c455))
* **mcp:** un lien vers Muffin pour chaque source et chaque collection ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([903cb31](https://github.com/IA-Generative/Muffin/commit/903cb313a9837cb8352e98ca2af0cf7954e1e682))
* **search:** chercher dans tous les points d'une collection sans cascade ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([60b7d2f](https://github.com/IA-Generative/Muffin/commit/60b7d2faade79d474eee6f33dd6443149f433c18))
* **sync:** contenu des collections copiées en lecture seule ([#464](https://github.com/IA-Generative/Muffin/issues/464)) ([318d16c](https://github.com/IA-Generative/Muffin/commit/318d16c4f8652debd7ec0bfbe3573d5da5f204b6))
* **sync:** reprendre une collection copiée en réindexant son index ([#462](https://github.com/IA-Generative/Muffin/issues/462), [#463](https://github.com/IA-Generative/Muffin/issues/463)) ([9f0b5dc](https://github.com/IA-Generative/Muffin/commit/9f0b5dc12939b14f105b0f6ed4147fa867f7243d))


### Dependencies

* **backend:** ajouter la bibliothèque MCP ([#467](https://github.com/IA-Generative/Muffin/issues/467)) ([6083392](https://github.com/IA-Generative/Muffin/commit/6083392e0cc6548afe02ef2a2fb7e3763c18c71e))

## [0.38.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.37.0...v0.38.0-rc) (2026-10-30)


### Features

* **search:** identifiant du document dans le payload des points Qdrant ([#468](https://github.com/IA-Generative/Muffin/issues/468)) ([58cbde1](https://github.com/IA-Generative/Muffin/commit/58cbde1a130e40aa60a6116f194391cb0bd80b33))

## [0.37.0](https://github.com/IA-Generative/Muffin/compare/v0.36.0...v0.37.0) (2026-10-30)


### Features

* **chart:** déployer le worker owui_sync et son CronJob de synchro ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([42a1847](https://github.com/IA-Generative/Muffin/commit/42a184714de92400587d5d2d0ffc2ea3fecc4d45))
* **enrichment:** résumé des fichiers copiés et description de leur collection ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([6f400b7](https://github.com/IA-Generative/Muffin/commit/6f400b7afc275a2ef5f5b29c5fff7d8b375e1a0b))
* **frontend:** écran des groupes, partage avec un groupe et droit d'écriture ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([5deedb3](https://github.com/IA-Generative/Muffin/commit/5deedb3fefc6557dac847c9e60059b0dbed7d193))
* **groups:** créer et gérer des groupes dans Muffin, membres par email ou sujet ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([f8e4e01](https://github.com/IA-Generative/Muffin/commit/f8e4e01b9f4e9468435cc52161cdee1417e0504a))
* **groups:** propriétaire d'un groupe et membres invités par email ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([be045f8](https://github.com/IA-Generative/Muffin/commit/be045f856a7b052a5e4fb1f672e5d2ad01236e9f))
* **search:** chercher les collections copiées d'Open WebUI sur place, avec les autres ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([bf7977f](https://github.com/IA-Generative/Muffin/commit/bf7977fe1afc8d97706c825942e31ec583703a04))
* **sharing:** partager une collection avec un groupe de Muffin ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([3396a4a](https://github.com/IA-Generative/Muffin/commit/3396a4ad383f8cfa6032033245238025d1d31f82))
* **sharing:** un partage qui permet d'écrire, lu ou écrit au choix ([#454](https://github.com/IA-Generative/Muffin/issues/454)) ([69f3285](https://github.com/IA-Generative/Muffin/commit/69f3285e2140536eab43c9f91ba78372b826fcf6))
* **sync:** client REST d'Open WebUI, pagination et reprises sur erreur transitoire ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([17f9aff](https://github.com/IA-Generative/Muffin/commit/17f9affe1112fa3017b70c295d82ebf596812d64))
* **sync:** copier les droits d'écriture d'Open WebUI sur les partages ([#454](https://github.com/IA-Generative/Muffin/issues/454)) ([fb11229](https://github.com/IA-Generative/Muffin/commit/fb11229404d0f3328f44b450f47bf02093ed4c15))
* **sync:** déclencher une synchro Open WebUI à la demande, réservé aux administrateurs ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([7756b34](https://github.com/IA-Generative/Muffin/commit/7756b34fb7d875053c9942b0cb68f54ccca2413d))
* **sync:** exposer les collections copiées d'Open WebUI et leurs partages en interne ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([c30974a](https://github.com/IA-Generative/Muffin/commit/c30974a77a191be41ef57b53bfd2613474386cc8))
* **sync:** exposer les fichiers copiés d'Open WebUI et leurs chunks en interne ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([b1b9f3a](https://github.com/IA-Generative/Muffin/commit/b1b9f3a686e5b26040e32449185783a2febbb122))
* **sync:** garder la description d'une collection copiée et ne pas la réindexer ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([25e8cc6](https://github.com/IA-Generative/Muffin/commit/25e8cc6543ef320af16873350025b963c7698023))
* **sync:** groupes effectifs d'un utilisateur et API interne des groupes copiés ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([b98061c](https://github.com/IA-Generative/Muffin/commit/b98061c46f6fca6ed9b2ef44abd96809de281e80))
* **sync:** groupes, membres et origine des ressources copiées d'Open WebUI ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([f9bbb71](https://github.com/IA-Generative/Muffin/commit/f9bbb71424bde062edc527930501b4ccd6b18cd4))
* **sync:** indiquer les fichiers copiés à résumer et retirer leurs résumés ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([b018a06](https://github.com/IA-Generative/Muffin/commit/b018a0601283f56fb06f17a8d3fe3d577bf36cb6))
* **sync:** le stockage lit un objet d'un autre système et ne le supprime jamais ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([4e1b14b](https://github.com/IA-Generative/Muffin/commit/4e1b14b57bcdd0d24ab23cce8ab3ffdbc9ef083b))
* **sync:** lister et supprimer les collections et fichiers copiés d'Open WebUI ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([36e9a3e](https://github.com/IA-Generative/Muffin/commit/36e9a3e3db9e3123331959e09830e464420f9e40))
* **sync:** signaler un modèle ou une dimension d'embedding incohérents ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([3075dab](https://github.com/IA-Generative/Muffin/commit/3075dab7cf7d521b578a0fd5d655e826e4aa2254))
* **sync:** squelette du worker owui_sync, sa file Celery et sa config ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([00ba78e](https://github.com/IA-Generative/Muffin/commit/00ba78e41b0c8fa2b44630dee598a4069436015c))
* **sync:** synchro complète en phases de petites tâches, avec nettoyage final ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([2e452b6](https://github.com/IA-Generative/Muffin/commit/2e452b64d37f6a7f31e6e9bac284535324435b67))
* **sync:** synchro périodique par un beat dédié, intervalle configurable ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([c4771a4](https://github.com/IA-Generative/Muffin/commit/c4771a4e4d1c34a34bd997bab4195d52ba733666))
* **sync:** tâche de synchro d'un fichier Open WebUI, ses chunks lus dans son Qdrant ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([4fc23a2](https://github.com/IA-Generative/Muffin/commit/4fc23a212bd3cef64af889db3a2965b74bc7ce99))
* **sync:** tâche de synchro d'un groupe Open WebUI et de ses membres ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([c00131e](https://github.com/IA-Generative/Muffin/commit/c00131ef695607c12438d8a6518dc878c0e9bdc6))
* **sync:** tâche de synchro d'une knowledge base Open WebUI et de ses lecteurs ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([0ab0e23](https://github.com/IA-Generative/Muffin/commit/0ab0e23538fb4ac3fe61a21cc1c8f009b11cd675))


### Bug Fixes

* **search:** une collection d'Open WebUI incompatible ne fait plus échouer la recherche ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([451f06c](https://github.com/IA-Generative/Muffin/commit/451f06cae719d7c154670e0e2943d8d6761b7370))
* **security:** refaire l'upgrade apk du frontend, brotli-libs CVE-2026-111497 ([5ba86e9](https://github.com/IA-Generative/Muffin/commit/5ba86e99a1c6cab3870b72d447f19a365634e877))

## [0.37.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.36.0...v0.37.0-rc) (2026-10-30)


### Features

* **chart:** déployer le worker owui_sync et son CronJob de synchro ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([f331e3a](https://github.com/IA-Generative/Muffin/commit/f331e3ab62d5ca02a9928abe868c42e9b0fa00a6))
* **enrichment:** résumé des fichiers copiés et description de leur collection ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([a88e4f1](https://github.com/IA-Generative/Muffin/commit/a88e4f17db545d9229002a5aeff7c5e3334ccc72))
* **frontend:** écran des groupes, partage avec un groupe et droit d'écriture ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([6556fc8](https://github.com/IA-Generative/Muffin/commit/6556fc88ba168d55766a07832119f4aa2517c165))
* **groups:** créer et gérer des groupes dans Muffin, membres par email ou sujet ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([1e2cb0b](https://github.com/IA-Generative/Muffin/commit/1e2cb0b584b14a80ed4b67a8b72afa6a87436765))
* **groups:** propriétaire d'un groupe et membres invités par email ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([568236d](https://github.com/IA-Generative/Muffin/commit/568236dfb0b56e31622bd7e03f589cfea63f4932))
* **search:** chercher les collections copiées d'Open WebUI sur place, avec les autres ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([8163d7a](https://github.com/IA-Generative/Muffin/commit/8163d7ab572285db3f75beae4803618e3c6de439))
* **sharing:** partager une collection avec un groupe de Muffin ([#455](https://github.com/IA-Generative/Muffin/issues/455)) ([009a46d](https://github.com/IA-Generative/Muffin/commit/009a46d9ecd55506ccf88073114a6dc925e58b2f))
* **sharing:** un partage qui permet d'écrire, lu ou écrit au choix ([#454](https://github.com/IA-Generative/Muffin/issues/454)) ([f5ddfb1](https://github.com/IA-Generative/Muffin/commit/f5ddfb12ef7baa336b8ce4faf56a6b9902ee789c))
* **sync:** client REST d'Open WebUI, pagination et reprises sur erreur transitoire ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([9c0ed19](https://github.com/IA-Generative/Muffin/commit/9c0ed194a5c2dbe2fe2382897fdc88b784dfb6ca))
* **sync:** copier les droits d'écriture d'Open WebUI sur les partages ([#454](https://github.com/IA-Generative/Muffin/issues/454)) ([8d9bd05](https://github.com/IA-Generative/Muffin/commit/8d9bd05c1c21888cf4dc40576b6c63def7f77e55))
* **sync:** déclencher une synchro Open WebUI à la demande, réservé aux administrateurs ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([d9ddd22](https://github.com/IA-Generative/Muffin/commit/d9ddd221b2fc67922bd456ae0f8df5a8cf0c535e))
* **sync:** exposer les collections copiées d'Open WebUI et leurs partages en interne ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([66e1762](https://github.com/IA-Generative/Muffin/commit/66e1762dbf7b2174c05d38c6341f938b1400258d))
* **sync:** exposer les fichiers copiés d'Open WebUI et leurs chunks en interne ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([2e1cc24](https://github.com/IA-Generative/Muffin/commit/2e1cc247947d1cd5443a0a18752afc9521d2f68e))
* **sync:** garder la description d'une collection copiée et ne pas la réindexer ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([dd2a5b8](https://github.com/IA-Generative/Muffin/commit/dd2a5b819e689f2b92d614d3f976c223e8ecb40c))
* **sync:** groupes effectifs d'un utilisateur et API interne des groupes copiés ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([221ab91](https://github.com/IA-Generative/Muffin/commit/221ab9100cf8f252dfc09b8a3c0f331350e1c83d))
* **sync:** groupes, membres et origine des ressources copiées d'Open WebUI ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([6a844ff](https://github.com/IA-Generative/Muffin/commit/6a844ffaf65b62e346dcb4998695b014dea9094a))
* **sync:** indiquer les fichiers copiés à résumer et retirer leurs résumés ([#457](https://github.com/IA-Generative/Muffin/issues/457)) ([6d2023c](https://github.com/IA-Generative/Muffin/commit/6d2023c4827884b9dcbb0b3547f12abe59985c10))
* **sync:** le stockage lit un objet d'un autre système et ne le supprime jamais ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([200de82](https://github.com/IA-Generative/Muffin/commit/200de823d2951a7bf4202fa04b12feecfe5c4c52))
* **sync:** lister et supprimer les collections et fichiers copiés d'Open WebUI ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([841b64a](https://github.com/IA-Generative/Muffin/commit/841b64ac8835ce3323170c8f600e4fa87361cbd7))
* **sync:** signaler un modèle ou une dimension d'embedding incohérents ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([1bdca81](https://github.com/IA-Generative/Muffin/commit/1bdca81a5843dc1ac55ab4121c11a7a5c067ae00))
* **sync:** squelette du worker owui_sync, sa file Celery et sa config ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([e918e11](https://github.com/IA-Generative/Muffin/commit/e918e11611449ab23942b9ab8cb9acce254cc473))
* **sync:** synchro complète en phases de petites tâches, avec nettoyage final ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([aca1fc5](https://github.com/IA-Generative/Muffin/commit/aca1fc5153c4cde338e4aa5f4f35b764130f45b3))
* **sync:** synchro périodique par un beat dédié, intervalle configurable ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([8bf5028](https://github.com/IA-Generative/Muffin/commit/8bf5028449aad5243e22e79414c8bbec62211e9c))
* **sync:** tâche de synchro d'un fichier Open WebUI, ses chunks lus dans son Qdrant ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([bf22356](https://github.com/IA-Generative/Muffin/commit/bf2235685594947facfe1d2b0a15857c09b8c881))
* **sync:** tâche de synchro d'un groupe Open WebUI et de ses membres ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([822df91](https://github.com/IA-Generative/Muffin/commit/822df913cd96bf41d55c2d48388a00f83aeb00b9))
* **sync:** tâche de synchro d'une knowledge base Open WebUI et de ses lecteurs ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([90e1397](https://github.com/IA-Generative/Muffin/commit/90e1397fe289cf054456976a48d53a995d43202e))


### Bug Fixes

* **search:** une collection d'Open WebUI incompatible ne fait plus échouer la recherche ([#453](https://github.com/IA-Generative/Muffin/issues/453)) ([a1954ab](https://github.com/IA-Generative/Muffin/commit/a1954ab3dd3c0fbec873121523e2a2fd3469c8f6))
* **security:** refaire l'upgrade apk du frontend, brotli-libs CVE-2026-111497 ([019dc34](https://github.com/IA-Generative/Muffin/commit/019dc3499d8016daf13e5e8bceddb94ce7c26f42))

## [0.36.0](https://github.com/IA-Generative/Muffin/compare/v0.35.0...v0.36.0) (2026-10-29)


### Features

* **collections:** choisir le moteur de description des images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([f8135d3](https://github.com/IA-Generative/Muffin/commit/f8135d33888c4579f63f54dc98e98cc7dd129593))
* **collections:** choisir qui décrit les images dans les paramètres de la collection ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([ff56771](https://github.com/IA-Generative/Muffin/commit/ff567712893c2049cb3196ba24f5a3f85c4114ca))
* **documents:** garder la description d'une région et le modèle qui l'a écrite ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([2585c50](https://github.com/IA-Generative/Muffin/commit/2585c5094ae9588958af3759349921d11c5a3b9d))
* **models:** lister les modèles du hub qui lisent les images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([5aff5ed](https://github.com/IA-Generative/Muffin/commit/5aff5eddf3ae75e7d0b716bc77710f221311a6c9))
* **ocr:** décrire les images et les tableaux des pages scannées pendant l'extraction ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([fd165de](https://github.com/IA-Generative/Muffin/commit/fd165dec3952e7b7d9fd4346e466a3cea93d7398))
* **ocr:** le pod vision accepte un modèle du hub qui lit les images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([811b62d](https://github.com/IA-Generative/Muffin/commit/811b62d9d0acac1c5bc728e752997a88327088aa))
* **ocr:** pod vision - Florence-2 base décrit les régions d'une page ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([9cab5ca](https://github.com/IA-Generative/Muffin/commit/9cab5ca3253ba6216f1a73bf31679a0797c00007))


### Bug Fixes

* **frontend:** la section captions manquait à SECTION_FIELDS ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([f6d8f7d](https://github.com/IA-Generative/Muffin/commit/f6d8f7ddd565b251ae6c6eefd7ea882467759751))
* **ocr:** pas de cd dans le RUN du Dockerfile vision, chemins absolus ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([eda8dda](https://github.com/IA-Generative/Muffin/commit/eda8dda5e1d31eb854b06274a1ae13995f31b898))

## [0.36.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.35.0...v0.36.0-rc) (2026-10-29)


### Features

* **collections:** choisir le moteur de description des images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([dca108d](https://github.com/IA-Generative/Muffin/commit/dca108dc8ccd6f302332a78449b0aa5c2eabf299))
* **collections:** choisir qui décrit les images dans les paramètres de la collection ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([f8fd489](https://github.com/IA-Generative/Muffin/commit/f8fd489ff594a2133752e938c54796df39f7f3c0))
* **documents:** garder la description d'une région et le modèle qui l'a écrite ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([0b074a0](https://github.com/IA-Generative/Muffin/commit/0b074a07325f37dfad64acc52fcedf17300e813b))
* **models:** lister les modèles du hub qui lisent les images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([023ef39](https://github.com/IA-Generative/Muffin/commit/023ef39b2c17a87872d233dba69195c6b1c5b65d))
* **ocr:** décrire les images et les tableaux des pages scannées pendant l'extraction ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([0590dd6](https://github.com/IA-Generative/Muffin/commit/0590dd63b3d2a3cd542427ab768bccc5c888376d))
* **ocr:** le pod vision accepte un modèle du hub qui lit les images ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([5cadbe1](https://github.com/IA-Generative/Muffin/commit/5cadbe1c7dee23acb696c908a0becc3a91323193))
* **ocr:** pod vision - Florence-2 base décrit les régions d'une page ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([1b63e16](https://github.com/IA-Generative/Muffin/commit/1b63e16965d023599af520e657d2405944abae72))


### Bug Fixes

* **frontend:** la section captions manquait à SECTION_FIELDS ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([c25c577](https://github.com/IA-Generative/Muffin/commit/c25c57742de11d56c8a035f39732a3f37bc6d65b))
* **ocr:** pas de cd dans le RUN du Dockerfile vision, chemins absolus ([#411](https://github.com/IA-Generative/Muffin/issues/411)) ([1abf477](https://github.com/IA-Generative/Muffin/commit/1abf477b7be541299a8a5c0ca9577dfdaade333a))

## [0.35.0](https://github.com/IA-Generative/Muffin/compare/v0.34.0...v0.35.0) (2026-10-28)


### Features

* **agent:** passages cités vérifiés par l'id et contrôle d'ancrage des citations ([#402](https://github.com/IA-Generative/Muffin/issues/402)) ([7b19371](https://github.com/IA-Generative/Muffin/commit/7b19371e98b971676c66a07cbb379b34036a23f1))


### Bug Fixes

* **agent:** rattacher les réponses à leurs sources, ou dire qu'elles n'en ont pas ([#402](https://github.com/IA-Generative/Muffin/issues/402)) ([3192026](https://github.com/IA-Generative/Muffin/commit/31920261b14336d0afd18aae8d35e4a0209df73e))

## [0.35.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.34.0...v0.35.0-rc) (2026-10-28)


### Features

* **agent:** passages cités vérifiés par l'id et contrôle d'ancrage des citations ([#402](https://github.com/IA-Generative/Muffin/issues/402)) ([86cbec0](https://github.com/IA-Generative/Muffin/commit/86cbec08ab381d050128ec3458f2826e242803a3))


### Bug Fixes

* **agent:** rattacher les réponses à leurs sources, ou dire qu'elles n'en ont pas ([#402](https://github.com/IA-Generative/Muffin/issues/402)) ([06840bf](https://github.com/IA-Generative/Muffin/commit/06840bf8f1a9cf96cb23acb2a0db6da3b750c34a))

## [0.34.0](https://github.com/IA-Generative/Muffin/compare/v0.33.1...v0.34.0) (2026-10-28)


### Features

* **agent:** interroger les données tabulaires en SQL avec correction d'erreur ([#433](https://github.com/IA-Generative/Muffin/issues/433)) ([def1efd](https://github.com/IA-Generative/Muffin/commit/def1efd6b0bfcf1265752af272b02b5e6a92b88f))
* **tabular:** garder toutes les feuilles d'un fichier en base et supprimer leurs Parquet ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([92d9c5f](https://github.com/IA-Generative/Muffin/commit/92d9c5feebcdf76e239d51227984ea714953e1b6))
* **tabular:** graphiques dans les réponses - create_chart, rendu, stockage, affichage ([#434](https://github.com/IA-Generative/Muffin/issues/434)) ([a423524](https://github.com/IA-Generative/Muffin/commit/a423524b9a587fd7423253b8c5d70f18cea03c05))
* **tabular:** lire les tableurs en flux, toutes les feuilles, un Parquet par feuille ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([8b274ce](https://github.com/IA-Generative/Muffin/commit/8b274cec083c4376003b16fd89017fafbdd079ea))
* **tabular:** onglet Données du document et documentation des bornes ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([28ebb32](https://github.com/IA-Generative/Muffin/commit/28ebb326d860bdbd6809976f0c00e4c45c7a64a3))
* **tabular:** profil par feuille et copie Parquet typée à l'ingestion, sans S3 dans DuckDB ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([7deb09a](https://github.com/IA-Generative/Muffin/commit/7deb09afd15a559b904710db30fe39f3984a5927))
* **tabular:** worker de requêtes SQL verrouillé sur les Parquet des feuilles ([#432](https://github.com/IA-Generative/Muffin/issues/432)) ([3bc4448](https://github.com/IA-Generative/Muffin/commit/3bc4448d3a61eb8ce3715b3a4f223291ff621868))

## [0.34.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.33.0...v0.34.0-rc) (2026-10-28)


### Features

* **agent:** interroger les données tabulaires en SQL avec correction d'erreur ([#433](https://github.com/IA-Generative/Muffin/issues/433)) ([99cbf00](https://github.com/IA-Generative/Muffin/commit/99cbf00558377469208de3fa2193f3fa563f0144))
* **tabular:** garder toutes les feuilles d'un fichier en base et supprimer leurs Parquet ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([af396d2](https://github.com/IA-Generative/Muffin/commit/af396d264f823f6f165885991ec2abf80e95a395))
* **tabular:** graphiques dans les réponses - create_chart, rendu, stockage, affichage ([#434](https://github.com/IA-Generative/Muffin/issues/434)) ([66ab2fb](https://github.com/IA-Generative/Muffin/commit/66ab2fbde950fedc2c91a930502e708ee97c40a1))
* **tabular:** lire les tableurs en flux, toutes les feuilles, un Parquet par feuille ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([3f6f8cc](https://github.com/IA-Generative/Muffin/commit/3f6f8ccf1d0bea2f3d7bc7c8ac4fe0f90c7fee9e))
* **tabular:** onglet Données du document et documentation des bornes ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([68d8aab](https://github.com/IA-Generative/Muffin/commit/68d8aab833d29bc518bf599f9b292fcfc7cf1e50))
* **tabular:** profil par feuille et copie Parquet typée à l'ingestion, sans S3 dans DuckDB ([#431](https://github.com/IA-Generative/Muffin/issues/431)) ([02f0251](https://github.com/IA-Generative/Muffin/commit/02f0251cf5fde5cec3183ddce0aea7617558756f))
* **tabular:** worker de requêtes SQL verrouillé sur les Parquet des feuilles ([#432](https://github.com/IA-Generative/Muffin/issues/432)) ([f048564](https://github.com/IA-Generative/Muffin/commit/f048564957f972cb391e4b082310cf3bcff4dcfc))


### Bug Fixes

* **agent:** borner ce que le SQL des requêtes tabulaires peut atteindre ([062bda7](https://github.com/IA-Generative/Muffin/commit/062bda7e12e79123a5255d754cc831c6acb48ca3))

## [0.33.1](https://github.com/IA-Generative/Muffin/compare/v0.33.0...v0.33.1) (2026-10-28)


### Bug Fixes

* **agent:** borner ce que le SQL des requêtes tabulaires peut atteindre ([062bda7](https://github.com/IA-Generative/Muffin/commit/062bda7e12e79123a5255d754cc831c6acb48ca3))

## [0.33.0](https://github.com/IA-Generative/Muffin/compare/v0.32.0...v0.33.0) (2026-10-28)


### Features

* **chart:** déployer les pods ocr-layout et ocr ([#406](https://github.com/IA-Generative/Muffin/issues/406), [#407](https://github.com/IA-Generative/Muffin/issues/407)) ([9c274c5](https://github.com/IA-Generative/Muffin/commit/9c274c5e6ccad56a58594fe835fbe919d8892d99))
* **documents:** garder en base le layout des pages scannées, le lire par l'API ([#409](https://github.com/IA-Generative/Muffin/issues/409)) ([b5e4e45](https://github.com/IA-Generative/Muffin/commit/b5e4e45faa198af09f6f95c3b5a13f74e9bfaeb5))
* **documents:** garder en base les tableaux lus sur les pages scannées ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([3ee4137](https://github.com/IA-Generative/Muffin/commit/3ee4137fda5c56068eb547fbfbaf6c7405c8bbcf))
* **ocr:** envoyer le layout des pages lues par les pods avec la page ([#409](https://github.com/IA-Generative/Muffin/issues/409)) ([4b7d4b2](https://github.com/IA-Generative/Muffin/commit/4b7d4b2a727e8d5231a8b5ea295cf12be1f875ed))
* **ocr:** lire les pages scannées avec les pods layout et ocr, repli Tesseract ([#408](https://github.com/IA-Generative/Muffin/issues/408)) ([ab4351d](https://github.com/IA-Generative/Muffin/commit/ab4351df3e4d6f522cb3c21adcd46c5fe337376e))
* **ocr:** lire les pages scannées avec les pods par défaut (chart, compose) ([8d5c277](https://github.com/IA-Generative/Muffin/commit/8d5c2774eb1a72ad0ae153074f5bdc6c72a8729e))
* **ocr:** lire les tableaux des pages scannées comme des tableaux, marqueur dans le texte ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([c825458](https://github.com/IA-Generative/Muffin/commit/c825458734ca1182285b0907cff764797afddbb0))
* **ocr:** niveau des titres dans le contrat des régions ([#408](https://github.com/IA-Generative/Muffin/issues/408)) ([fb9a384](https://github.com/IA-Generative/Muffin/commit/fb9a384d5db0dc7815af5050517ca2bb82b9ac17))
* **ocr:** pod layout - régions et ordre de lecture avec PP-DocLayoutV3 ([#406](https://github.com/IA-Generative/Muffin/issues/406)) ([a045c37](https://github.com/IA-Generative/Muffin/commit/a045c3719f8ed78315a43e5b871327ff237e0877))
* **ocr:** pod ocr - texte des régions avec PP-OCRv5 mobile en ONNX ([#407](https://github.com/IA-Generative/Muffin/issues/407)) ([da2dc02](https://github.com/IA-Generative/Muffin/commit/da2dc02d063de8a1849fd14af21991c08dde8c77))
* **ocr:** pod table - structure des tableaux avec SLANet_plus, texte des cellules ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([8382368](https://github.com/IA-Generative/Muffin/commit/838236827c73fd7a5c9ace4a297c8a26538ca665))
* **ocr:** socle de l'extraction par layout - contrats, queues, réglages ([#405](https://github.com/IA-Generative/Muffin/issues/405)) ([143c6d8](https://github.com/IA-Generative/Muffin/commit/143c6d8affdff50d5c0ca48f311d2ec5216bde65))

## [0.33.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.33.0-rc...v0.33.0-rc.1) (2026-10-28)


### Features

* **documents:** garder en base les tableaux lus sur les pages scannées ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([7f47e7a](https://github.com/IA-Generative/Muffin/commit/7f47e7ae4e870e90b32f95551f76a89ea657123c))
* **ocr:** lire les tableaux des pages scannées comme des tableaux, marqueur dans le texte ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([81226dd](https://github.com/IA-Generative/Muffin/commit/81226dd905c29783f2536615004d2e909868b210))
* **ocr:** pod table - structure des tableaux avec SLANet_plus, texte des cellules ([#410](https://github.com/IA-Generative/Muffin/issues/410)) ([f0f0f92](https://github.com/IA-Generative/Muffin/commit/f0f0f92fc758d083b90456639f7cad7a2496b854))

## [0.33.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.32.0...v0.33.0-rc) (2026-10-28)


### Features

* **chart:** déployer les pods ocr-layout et ocr ([#406](https://github.com/IA-Generative/Muffin/issues/406), [#407](https://github.com/IA-Generative/Muffin/issues/407)) ([c4acec7](https://github.com/IA-Generative/Muffin/commit/c4acec7ea6d5026c31c7020133765c5075cfd298))
* **documents:** garder en base le layout des pages scannées, le lire par l'API ([#409](https://github.com/IA-Generative/Muffin/issues/409)) ([ad8a15d](https://github.com/IA-Generative/Muffin/commit/ad8a15db283a06ec4e102701ef854af65a7db634))
* **ocr:** envoyer le layout des pages lues par les pods avec la page ([#409](https://github.com/IA-Generative/Muffin/issues/409)) ([8d80f17](https://github.com/IA-Generative/Muffin/commit/8d80f17e73fa0e372800c1687fd2c24019a6a0bb))
* **ocr:** lire les pages scannées avec les pods layout et ocr, repli Tesseract ([#408](https://github.com/IA-Generative/Muffin/issues/408)) ([a7c395b](https://github.com/IA-Generative/Muffin/commit/a7c395b8c5c639956a5c7c8c178dc7ebc1ff7265))
* **ocr:** lire les pages scannées avec les pods par défaut (chart, compose) ([784cbeb](https://github.com/IA-Generative/Muffin/commit/784cbeb483489bbdeba0d68162b402d44e5866ac))
* **ocr:** niveau des titres dans le contrat des régions ([#408](https://github.com/IA-Generative/Muffin/issues/408)) ([c60dd2b](https://github.com/IA-Generative/Muffin/commit/c60dd2b338fc37a179437f25fce8234e74183f24))
* **ocr:** pod layout - régions et ordre de lecture avec PP-DocLayoutV3 ([#406](https://github.com/IA-Generative/Muffin/issues/406)) ([0de9510](https://github.com/IA-Generative/Muffin/commit/0de95108bdf4ea51955e8519fe16792c66330c5a))
* **ocr:** pod ocr - texte des régions avec PP-OCRv5 mobile en ONNX ([#407](https://github.com/IA-Generative/Muffin/issues/407)) ([6ecc357](https://github.com/IA-Generative/Muffin/commit/6ecc357cf1078d1cca9e7c8d41cd97ff2ff28990))
* **ocr:** socle de l'extraction par layout - contrats, queues, réglages ([#405](https://github.com/IA-Generative/Muffin/issues/405)) ([61cd06d](https://github.com/IA-Generative/Muffin/commit/61cd06da55004584486ca25d881d33224c33c27a))

## [0.32.0](https://github.com/IA-Generative/Muffin/compare/v0.31.1...v0.32.0) (2026-10-27)


### Features

* **agent:** ask which collection to search when none stands out ([b7b71af](https://github.com/IA-Generative/Muffin/commit/b7b71af5b226d192a5c51f1e4cab4ee119c8fa7c))
* **agent:** stream the answer to the chat while it is being written ([1ded1e0](https://github.com/IA-Generative/Muffin/commit/1ded1e0faa255fef770b0949867c8f7b232fba31))
* **frontend:** picture the estimated energy as the time of a LED bulb and as AA batteries ([8b5c38b](https://github.com/IA-Generative/Muffin/commit/8b5c38b74d1ad0cfacf594f9a342711954ac29f8))
* **frontend:** show the time, CPU, memory and estimated energy of the tasks in the usage page ([cb16625](https://github.com/IA-Generative/Muffin/commit/cb16625cd1d8f8d0eee582cf9c144cc60a79d50c))
* **frontend:** usage page with water and energy side by side, tabs, and a charging phone battery ([ccad415](https://github.com/IA-Generative/Muffin/commit/ccad4156bdc55bd9299fa76629938d4557c10a3b))
* **usage:** record the time, CPU and memory of the worker tasks and the agent's steps ([84f3c37](https://github.com/IA-Generative/Muffin/commit/84f3c373351ecb706f14eb6df8f7f926ad7a95f9))
* **workers:** report the time, CPU and memory of each task, and of each step of the agent ([41fab90](https://github.com/IA-Generative/Muffin/commit/41fab90f2a15bb938b372cb942427f603d7d9a60))


### Bug Fixes

* **agent:** ask the user what they meant instead of replanning when the results are not enough ([cd6adbc](https://github.com/IA-Generative/Muffin/commit/cd6adbca73310a91362996e85c86af5831d9c995))

## [0.32.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.31.1...v0.32.0-rc) (2026-10-27)


### Features

* **agent:** ask which collection to search when none stands out ([66b1bda](https://github.com/IA-Generative/Muffin/commit/66b1bdaa8aa7d746f7d4c790e20233e97480b1d4))
* **agent:** stream the answer to the chat while it is being written ([c9d58eb](https://github.com/IA-Generative/Muffin/commit/c9d58ebe3a3289118956f107d2ecc8c92a7c9583))
* **frontend:** picture the estimated energy as the time of a LED bulb and as AA batteries ([9a471f6](https://github.com/IA-Generative/Muffin/commit/9a471f6996e39c2b17064b1d07c701f9fae84362))
* **frontend:** show the time, CPU, memory and estimated energy of the tasks in the usage page ([acdcf8e](https://github.com/IA-Generative/Muffin/commit/acdcf8ec8b194b8d3be815810e22439a7c0a38c2))
* **frontend:** usage page with water and energy side by side, tabs, and a charging phone battery ([f499ff6](https://github.com/IA-Generative/Muffin/commit/f499ff620d4780d7705fa98221f496f881ef2e3b))
* **usage:** record the time, CPU and memory of the worker tasks and the agent's steps ([d262715](https://github.com/IA-Generative/Muffin/commit/d2627152826a0abfbcd64476849cdc726ed38c05))
* **workers:** report the time, CPU and memory of each task, and of each step of the agent ([fb7d985](https://github.com/IA-Generative/Muffin/commit/fb7d985f0ec26ab7942d5a1fae0a3aa52734acfa))


### Bug Fixes

* **agent:** ask the user what they meant instead of replanning when the results are not enough ([85c157e](https://github.com/IA-Generative/Muffin/commit/85c157e3b4356e9e22fe187fd33b8d02cc2febc1))

## [0.31.1](https://github.com/IA-Generative/Muffin/compare/v0.31.0...v0.31.1) (2026-10-26)


### Bug Fixes

* **helm:** allow KEDA to reach Redis ([8626258](https://github.com/IA-Generative/Muffin/commit/8626258ccb7ec9030735c234e3bcb8d06107c50e))

## [0.31.0](https://github.com/IA-Generative/Muffin/compare/v0.30.0...v0.31.0) (2026-10-23)


### Features

* **collections:** estimate the cost of settings that are typed and not saved yet ([#375](https://github.com/IA-Generative/Muffin/issues/375)) ([6f8ddf9](https://github.com/IA-Generative/Muffin/commit/6f8ddf998e0bd62d0fb8b670fc306a2775916ac7))
* **collections:** the estimate of unsaved settings can take the way the chunks are cut ([24963b1](https://github.com/IA-Generative/Muffin/commit/24963b120b4c585bc0d877a6494c9efb47ba868c))
* **frontend:** building blocks of the guided settings: fields, collapsible sections, profile cards ([ccaacda](https://github.com/IA-Generative/Muffin/commit/ccaacdad484a5b97ff3f06c5e8362b03c6f0e918))
* **frontend:** draft, profiles and plain-language summaries of a collection's settings ([f7d71ea](https://github.com/IA-Generative/Muffin/commit/f7d71ea53d896a333f9282cd11e09500905ae3da))
* **frontend:** flag a partial summary with the pages it covers ([#375](https://github.com/IA-Generative/Muffin/issues/375)) ([12b7cc0](https://github.com/IA-Generative/Muffin/commit/12b7cc0408cc56cfd2cc2a8a7058535cd56e5ab8))
* **frontend:** guide the settings of a collection with a setup wizard and one save for everything ([a222d75](https://github.com/IA-Generative/Muffin/commit/a222d75357bb7d432080fa1f9fa8235cc6e3f9fa))
* **frontend:** long documents section in the collection settings, with its estimate ([#375](https://github.com/IA-Generative/Muffin/issues/375)) ([0a9c787](https://github.com/IA-Generative/Muffin/commit/0a9c7874517cd68868ab09c0e1d8a76e4c6635bb))
* **frontend:** validate the long documents settings and call the estimate ([#375](https://github.com/IA-Generative/Muffin/issues/375)) ([b25501a](https://github.com/IA-Generative/Muffin/commit/b25501a2dcb1cdcba5e16e72ce1f9ed1a88c96e3))

## [0.30.0](https://github.com/IA-Generative/Muffin/compare/v0.29.1...v0.30.0) (2026-10-23)


### Features

* **agent:** flag partial summaries to the sufficiency judge ([9793aef](https://github.com/IA-Generative/Muffin/commit/9793aefff98fe3d7f65cd3c4018be4cf5df88336))
* **enrichment:** send a document's windows a few at a time, each ending the next of its lane ([61e416c](https://github.com/IA-Generative/Muffin/commit/61e416cef9857e7c986b9ec0ed13cd449470f41f))
* **indexing:** choose the windows and pages of a long document the same way every time ([#373](https://github.com/IA-Generative/Muffin/issues/373)) ([8af2e4c](https://github.com/IA-Generative/Muffin/commit/8af2e4cff49b03f3531bcf57ad44fc33fe8472ac))
* **indexing:** estimate the calls to the model a document costs, checked against the worker ([#373](https://github.com/IA-Generative/Muffin/issues/373)) ([02423f3](https://github.com/IA-Generative/Muffin/commit/02423f3abdf6faa150c2eb0e78c529c3617e0c25))
* **indexing:** fingerprint what a stage reads of a long document, only when it reads a part ([#373](https://github.com/IA-Generative/Muffin/issues/373)) ([6255cad](https://github.com/IA-Generative/Muffin/commit/6255cad14d9d908f101eb49899ca2d3a72a22f7d))
* **indexing:** keep the pages a summary was made from, and prune the windows no longer read ([#373](https://github.com/IA-Generative/Muffin/issues/373)) ([9f0a2e6](https://github.com/IA-Generative/Muffin/commit/9f0a2e6ffc60834de3cf9774aacc06ef355e8bcd))
* **indexing:** settings to read only part of a long document, validated as a whole ([#373](https://github.com/IA-Generative/Muffin/issues/373)) ([2fe75f3](https://github.com/IA-Generative/Muffin/commit/2fe75f348b0deff20791b3171c59ef86bb6901c3))
* **worker:** read only a drawn share of the windows of a long document for qa and entities ([59247bf](https://github.com/IA-Generative/Muffin/commit/59247bf7b059f186453e68bbf7e3e492da07c0a5))
* **worker:** summarize only the stretches of pages asked and say the summary is partial ([1c05d07](https://github.com/IA-Generative/Muffin/commit/1c05d0739f140c046e14ceae65a925302e61864d))


### Bug Fixes

* **enrichment:** send the windows of a document below its chunking and summary ([8d85e17](https://github.com/IA-Generative/Muffin/commit/8d85e17c925de899e746d974cba5e5c608743086))

## [0.29.1](https://github.com/IA-Generative/Muffin/compare/v0.29.0...v0.29.1) (2026-10-23)


### Bug Fixes

* **chat:** frame the cited passage where it is on the page in the source modal ([03185b8](https://github.com/IA-Generative/Muffin/commit/03185b85fcf8d378bf0a91d2c84d4524cc245c50))

## [0.29.0](https://github.com/IA-Generative/Muffin/compare/v0.28.0...v0.29.0) (2026-10-23)


### Features

* **agent:** end the run on multiple-choice questions instead of waiting for an answer ([#344](https://github.com/IA-Generative/Muffin/issues/344)) ([a3d4f46](https://github.com/IA-Generative/Muffin/commit/a3d4f468027ae772e2ed880dc199e588a9605bf4))
* **chat:** an answer goes on with the collections and web search of the run that asked ([#344](https://github.com/IA-Generative/Muffin/issues/344)) ([2fc57e4](https://github.com/IA-Generative/Muffin/commit/2fc57e447663b43cd665055c873b9313a9bea7b2))
* **chat:** card to answer the assistant's questions, in one click or in free text ([#344](https://github.com/IA-Generative/Muffin/issues/344)) ([7cf75ff](https://github.com/IA-Generative/Muffin/commit/7cf75ffb152966531568b81c934c514144c4aafc))
* **chat:** keep the assistant's questions with its message and take the answers as a run ([#344](https://github.com/IA-Generative/Muffin/issues/344)) ([2d05111](https://github.com/IA-Generative/Muffin/commit/2d051112d19d840c0f32116e2e92cc8cb71842a4))


### Bug Fixes

* **helm:** give the Qdrant pods the resources the namespace quota requires ([4f81c2d](https://github.com/IA-Generative/Muffin/commit/4f81c2dd750d019d6add89eb91f37dffb5c60707))


### Code Refactoring

* **chat:** answer the questions of a run by its id and report them on the run ([#344](https://github.com/IA-Generative/Muffin/issues/344)) ([9f2c22a](https://github.com/IA-Generative/Muffin/commit/9f2c22ab287809705fe7498b20930b2509653632))

## [0.28.0](https://github.com/IA-Generative/Muffin/compare/v0.27.0...v0.28.0) (2026-10-23)


### Features

* **agent:** decide 'already answered' on the dense cosine, look at the best of 3 candidates ([#355](https://github.com/IA-Generative/Muffin/issues/355)) ([b19b3ca](https://github.com/IA-Generative/Muffin/commit/b19b3ca7e230df15f4661bdc6cf8dfe0f8399809))
* **search:** replace Meilisearch with Qdrant hybrid search (dense + BM25 IDF, RRF) ([e2b5403](https://github.com/IA-Generative/Muffin/commit/e2b5403254eeb9a0a79fa89716af2d3834dbcc98))


### Bug Fixes

* **ci:** start the Qdrant service in the backend unit tests ([#355](https://github.com/IA-Generative/Muffin/issues/355)) ([e8202c5](https://github.com/IA-Generative/Muffin/commit/e8202c5f0525fa5d0844b674f906bbaec7187bc2))
* **release:** bump every Python service and its uv.lock with release-please ([d7208af](https://github.com/IA-Generative/Muffin/commit/d7208af870c0cd183cfb05457103ec0787d3f8ee))
* **release:** bump muffin-backend in backend/uv.lock with release-please ([3d654a1](https://github.com/IA-Generative/Muffin/commit/3d654a12d237ffb39cff5c572aa9660b8521fec8))


### Dependencies

* **helm:** replace Meilisearch with a Qdrant sub-chart and a nightly snapshot ([#355](https://github.com/IA-Generative/Muffin/issues/355)) ([bb842ec](https://github.com/IA-Generative/Muffin/commit/bb842eccbb3b1e2376c908737d8a781f2e8c50f1))
* **search:** add a Qdrant service to Docker Compose, the test stack and CI ([#355](https://github.com/IA-Generative/Muffin/issues/355)) ([e86df4f](https://github.com/IA-Generative/Muffin/commit/e86df4f3b736531818e1a79f888b823f5a7f4465))

## [0.27.0](https://github.com/IA-Generative/Muffin/compare/v0.26.0...v0.27.0) (2026-10-23)


### Features

* **chat:** highlight the cited passage in the source modal, with a pager between cited pages ([6b484e2](https://github.com/IA-Generative/Muffin/commit/6b484e214d1a18d150b648c844433ed12640031d)), closes [#349](https://github.com/IA-Generative/Muffin/issues/349)
* **chunking:** keep the exact position of each chunk in its pages and frame cited chunks there ([2ca9f1e](https://github.com/IA-Generative/Muffin/commit/2ca9f1ef1d47bf7b85b91065fc56f7c573199b14)), closes [#353](https://github.com/IA-Generative/Muffin/issues/353)
* **documents:** keep the positioned text of pages, frame the cited passage on the screenshot ([a960728](https://github.com/IA-Generative/Muffin/commit/a96072875af08e4babf646718cd9a98747ec439e)), closes [#350](https://github.com/IA-Generative/Muffin/issues/350)
* **entities:** find each entity in the text and keep the sentence behind each relation ([02a2bb4](https://github.com/IA-Generative/Muffin/commit/02a2bb478fa8c939e959fcee875a3e9b70b5c66c)), closes [#352](https://github.com/IA-Generative/Muffin/issues/352)
* **qa:** frame the source of a question-answer pair where its passage is, in the tab and the chat ([6ab5df7](https://github.com/IA-Generative/Muffin/commit/6ab5df77dda1d257b6e80fd842ece85320586184)), closes [#351](https://github.com/IA-Generative/Muffin/issues/351)

## [0.27.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.26.0...v0.27.0-rc) (2026-10-23)


### Features

* **chat:** highlight the cited passage in the source modal, with a pager between cited pages ([12560d1](https://github.com/IA-Generative/Muffin/commit/12560d1f7b8db7a52772c07a9b41f2f12ed11329)), closes [#349](https://github.com/IA-Generative/Muffin/issues/349)
* **chunking:** keep the exact position of each chunk in its pages and frame cited chunks there ([fd08434](https://github.com/IA-Generative/Muffin/commit/fd08434b891b7cc169906530f11c45b950a55e91)), closes [#353](https://github.com/IA-Generative/Muffin/issues/353)
* **documents:** keep the positioned text of pages, frame the cited passage on the screenshot ([17aace2](https://github.com/IA-Generative/Muffin/commit/17aace2771f8ea78d6e18a85fba5ad8227f84a06)), closes [#350](https://github.com/IA-Generative/Muffin/issues/350)
* **entities:** find each entity in the text and keep the sentence behind each relation ([7f87886](https://github.com/IA-Generative/Muffin/commit/7f878868a02273bce81616b2607333c8779a2369)), closes [#352](https://github.com/IA-Generative/Muffin/issues/352)
* **qa:** frame the source of a question-answer pair where its passage is, in the tab and the chat ([1997bc3](https://github.com/IA-Generative/Muffin/commit/1997bc3cd8fe71f772357c230346ed9c6124f584)), closes [#351](https://github.com/IA-Generative/Muffin/issues/351)

## [0.26.0](https://github.com/IA-Generative/Muffin/compare/v0.25.0...v0.26.0) (2026-10-22)


### Features

* **documents:** relaunch the indexing of documents that ended in error, one by one or in bulk ([8389509](https://github.com/IA-Generative/Muffin/commit/8389509c5a7f9bf94d512d0171a7b2eeea43089b)), closes [#340](https://github.com/IA-Generative/Muffin/issues/340)

## [0.26.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.25.0...v0.26.0-rc) (2026-10-22)


### Features

* **documents:** relaunch the indexing of documents that ended in error, one by one or in bulk ([4378956](https://github.com/IA-Generative/Muffin/commit/4378956ce210fb40b6c5112afe0ddd084af9b3b4)), closes [#340](https://github.com/IA-Generative/Muffin/issues/340)

## [0.25.0](https://github.com/IA-Generative/Muffin/compare/v0.24.0...v0.25.0) (2026-10-22)


### Features

* **import:** at most a window of a ZIP import's documents are extracted at a time ([39337a4](https://github.com/IA-Generative/Muffin/commit/39337a4dc5e8c5781260d0fe278c20414c3ccc22)), closes [#335](https://github.com/IA-Generative/Muffin/issues/335)
* **import:** read a big ZIP in batches of files, a window of them at a time ([5de4d01](https://github.com/IA-Generative/Muffin/commit/5de4d01195b3995cb190b9d333e17b71bd92f9fb)), closes [#334](https://github.com/IA-Generative/Muffin/issues/334)

## [0.25.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.24.0...v0.25.0-rc) (2026-10-22)


### Features

* **import:** at most a window of a ZIP import's documents are extracted at a time ([dfabd3e](https://github.com/IA-Generative/Muffin/commit/dfabd3e6f9f8d8417e34e8c4dfad806dc69d1a5a)), closes [#335](https://github.com/IA-Generative/Muffin/issues/335)
* **import:** read a big ZIP in batches of files, a window of them at a time ([8a1b3ab](https://github.com/IA-Generative/Muffin/commit/8a1b3aba90ef96e22cfb7ba436ece7367be1cc64)), closes [#334](https://github.com/IA-Generative/Muffin/issues/334)

## [0.24.0](https://github.com/IA-Generative/Muffin/compare/v0.23.1...v0.24.0) (2026-10-22)


### Features

* **documents:** extract a long PDF in ranges of pages, with its progress and an estimate in logs ([9d83882](https://github.com/IA-Generative/Muffin/commit/9d8388273da888348b0241b34f6c454779240a38)), closes [#331](https://github.com/IA-Generative/Muffin/issues/331)

## [0.23.1](https://github.com/IA-Generative/Muffin/compare/v0.23.0...v0.23.1) (2026-10-22)


### Bug Fixes

* **documents:** log a long document's progress, refuse non-page answers, parallelize its processing ([f28b3e9](https://github.com/IA-Generative/Muffin/commit/f28b3e9d3838cd672f46db263dcad778fc50b2e6)), closes [#324](https://github.com/IA-Generative/Muffin/issues/324)
* **tasks:** make a revoked task stay revoked, wherever it is, with the tasks it started ([09fd4b3](https://github.com/IA-Generative/Muffin/commit/09fd4b309bcd44838f028f26776e73c29f8fb569)), closes [#326](https://github.com/IA-Generative/Muffin/issues/326)

## [0.23.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.23.0...v0.23.1-rc) (2026-10-22)


### Bug Fixes

* **documents:** log a long document's progress, refuse non-page answers, parallelize its processing ([4311c62](https://github.com/IA-Generative/Muffin/commit/4311c62dbce53405a0c7b02250ffbadf7db91a75)), closes [#324](https://github.com/IA-Generative/Muffin/issues/324)
* **tasks:** make a revoked task stay revoked, wherever it is, with the tasks it started ([1119f60](https://github.com/IA-Generative/Muffin/commit/1119f606b9210ba2d054e016c19158ce5ca92dee)), closes [#326](https://github.com/IA-Generative/Muffin/issues/326)

## [0.23.0](https://github.com/IA-Generative/Muffin/compare/v0.22.0...v0.23.0) (2026-10-22)


### Features

* **chunking:** actually chunk by LLM, and make it the default strategy ([7a18370](https://github.com/IA-Generative/Muffin/commit/7a18370ff4a5c3b2c3b546a3bf2e6caa8401c9c7)), closes [#319](https://github.com/IA-Generative/Muffin/issues/319)

## [0.23.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.22.0...v0.23.0-rc) (2026-10-22)


### Features

* **chunking:** actually chunk by LLM, and make it the default strategy ([8c7f0f2](https://github.com/IA-Generative/Muffin/commit/8c7f0f23252610f18791e65ef8ce3fed0cfc17a9)), closes [#319](https://github.com/IA-Generative/Muffin/issues/319)

## [0.22.0](https://github.com/IA-Generative/Muffin/compare/v0.21.0...v0.22.0) (2026-10-22)


### Features

* **documents:** fetch a URL document again on demand, and give a long one time to download ([c7f7aef](https://github.com/IA-Generative/Muffin/commit/c7f7aefefce902bfa0cb7e3bdf85a2e96b140938)), closes [#312](https://github.com/IA-Generative/Muffin/issues/312)


### Bug Fixes

* **tests:** build the same ZIP bytes at every call in the collection import tests ([894d7a7](https://github.com/IA-Generative/Muffin/commit/894d7a7c4a690425591bfc21d3cc0e9b30a712fa)), closes [#314](https://github.com/IA-Generative/Muffin/issues/314)

## [0.22.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.21.0...v0.22.0-rc) (2026-10-22)


### Features

* **documents:** fetch a URL document again on demand, and give a long one time to download ([3041465](https://github.com/IA-Generative/Muffin/commit/30414654f27c8c1c24ba1f8a57b9e6e6933ebcf0)), closes [#312](https://github.com/IA-Generative/Muffin/issues/312)


### Bug Fixes

* **tests:** build the same ZIP bytes at every call in the collection import tests ([66ce78d](https://github.com/IA-Generative/Muffin/commit/66ce78dd8afa95176236b88a28f9bf7250e651cf)), closes [#314](https://github.com/IA-Generative/Muffin/issues/314)

## [0.21.0](https://github.com/IA-Generative/Muffin/compare/v0.20.0...v0.21.0) (2026-10-22)


### Features

* **tasks:** structured task logs, sent as tasks run and followed live by task or document ([cac15c7](https://github.com/IA-Generative/Muffin/commit/cac15c70256b528c7fbf3df7e0efa1b870167d36)), closes [#305](https://github.com/IA-Generative/Muffin/issues/305)


### Bug Fixes

* **documents:** no size or count limit by default on ZIP imports and uploaded files ([a195909](https://github.com/IA-Generative/Muffin/commit/a195909406a17dd788b8a5d64ea0b63812ea9f1d)), closes [#308](https://github.com/IA-Generative/Muffin/issues/308)

## [0.21.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.20.0...v0.21.0-rc) (2026-10-22)


### Features

* **tasks:** structured task logs, sent as tasks run and followed live by task or document ([af4b8d0](https://github.com/IA-Generative/Muffin/commit/af4b8d034ee061f48239cd3ab7e69a9bf3d1231f)), closes [#305](https://github.com/IA-Generative/Muffin/issues/305)


### Bug Fixes

* **documents:** no size or count limit by default on ZIP imports and uploaded files ([95ae720](https://github.com/IA-Generative/Muffin/commit/95ae720cfa21e752d8578e48b0ff7a8dcbc2ed2c)), closes [#308](https://github.com/IA-Generative/Muffin/issues/308)

## [0.20.0](https://github.com/IA-Generative/Muffin/compare/v0.19.1...v0.20.0) (2026-10-21)


### Features

* **documents:** hash every file, and tell when the same file or URL is added twice ([0a60930](https://github.com/IA-Generative/Muffin/commit/0a6093022231645b189c2b518c8a7a9ed47bdf7d))
* **frontend:** ask before adding a file or a URL the collection already has ([f927c40](https://github.com/IA-Generative/Muffin/commit/f927c40d5424c84fda9ab0980cb7d7c5885f81b2))
* **pipeline:** reuse what was computed for the same file, stage by stage ([52a7172](https://github.com/IA-Generative/Muffin/commit/52a7172ff4aa2548ffac127f62ca3bcbeecee8e3)), closes [#300](https://github.com/IA-Generative/Muffin/issues/300)


### Bug Fixes

* **pipeline:** make the pipeline's writes idempotent, and delete what it derives with the document ([09c2039](https://github.com/IA-Generative/Muffin/commit/09c20398462dbc3f304cff8ce90ca24307d6cccc)), closes [#299](https://github.com/IA-Generative/Muffin/issues/299)
* **worker:** stop killing long tasks, bound what can hang where it happens ([f97aae9](https://github.com/IA-Generative/Muffin/commit/f97aae9d50476b35b4d1e848e678051725b75601)), closes [#294](https://github.com/IA-Generative/Muffin/issues/294)


### Code Refactoring

* **worker:** split document_process into extraction, enrichment and import/rebuild pods ([1815930](https://github.com/IA-Generative/Muffin/commit/1815930167e6d75ae1f7bcd11940effd15db5a61)), closes [#291](https://github.com/IA-Generative/Muffin/issues/291)

## [0.20.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.19.1...v0.20.0-rc) (2026-10-21)


### Features

* **documents:** hash every file, and tell when the same file or URL is added twice ([1cb34ba](https://github.com/IA-Generative/Muffin/commit/1cb34ba953c514606e2c283455bf346f8f545b46))
* **frontend:** ask before adding a file or a URL the collection already has ([de3d12e](https://github.com/IA-Generative/Muffin/commit/de3d12ec484c982136303d7ff5cdf949c9c634c0))
* **pipeline:** reuse what was computed for the same file, stage by stage ([abff243](https://github.com/IA-Generative/Muffin/commit/abff2434cc9f6bbf9fef40df23aeb2db1724eb9b)), closes [#300](https://github.com/IA-Generative/Muffin/issues/300)


### Bug Fixes

* **pipeline:** make the pipeline's writes idempotent, and delete what it derives with the document ([5e47ed1](https://github.com/IA-Generative/Muffin/commit/5e47ed1181b7d553210e0edd26a1a715c0478501)), closes [#299](https://github.com/IA-Generative/Muffin/issues/299)
* **worker:** stop killing long tasks, bound what can hang where it happens ([ddc6b2b](https://github.com/IA-Generative/Muffin/commit/ddc6b2b7067ba730e6e91caac9e74c569aee5ed8)), closes [#294](https://github.com/IA-Generative/Muffin/issues/294)


### Code Refactoring

* **worker:** split document_process into extraction, enrichment and import/rebuild pods ([0154215](https://github.com/IA-Generative/Muffin/commit/0154215b10c6c81eaa142016cd1a9819b60713a1)), closes [#291](https://github.com/IA-Generative/Muffin/issues/291)

## [0.19.1](https://github.com/IA-Generative/Muffin/compare/v0.19.0...v0.19.1) (2026-10-21)


### Bug Fixes

* **documents:** ask when a URL is fetched again as it is added, and process the files URLs serve ([ba41c4b](https://github.com/IA-Generative/Muffin/commit/ba41c4b2fc2b0ee22748adfa98cb35b46567d510)), closes [#19](https://github.com/IA-Generative/Muffin/issues/19)

## [0.19.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.19.0...v0.19.1-rc) (2026-10-21)


### Bug Fixes

* **documents:** ask when a URL is fetched again as it is added, and process the files URLs serve ([8f092f6](https://github.com/IA-Generative/Muffin/commit/8f092f60ba17bb4b7bd5838bf7089d5f8b375ed8)), closes [#19](https://github.com/IA-Generative/Muffin/issues/19)

## [0.19.0](https://github.com/IA-Generative/Muffin/compare/v0.18.0...v0.19.0) (2026-10-21)


### Features

* **chat:** suggest starter questions on a new conversation, answered from the stored QA pair ([07a9425](https://github.com/IA-Generative/Muffin/commit/07a942595509bd9d9848a6bb43e127f146b1de00))
* **collections:** rebuild a collection's search index blue/green on an embedding model change ([7b1a695](https://github.com/IA-Generative/Muffin/commit/7b1a6954c8606524e3cc6adf11b31f7715aa97d7))
* **documents:** refresh URL documents on a schedule, reindexing only when the page changed ([01d9592](https://github.com/IA-Generative/Muffin/commit/01d959273d460552d9a44967471d9b75ae9f5769)), closes [#19](https://github.com/IA-Generative/Muffin/issues/19)
* **evaluation:** add golden QA pairs, kept out of the retriever, to measure it fairly ([d612583](https://github.com/IA-Generative/Muffin/commit/d6125839a042ffc8eef7acce85de530585beee4a))


### Bug Fixes

* **collections:** import ZIPs of any size, streamed to storage and extracted member by member ([3ffb006](https://github.com/IA-Generative/Muffin/commit/3ffb00670c72211aa180110967b80f7bcf28688d))
* **collections:** refuse a ZIP announcing too many entries before reading its directory ([06a8394](https://github.com/IA-Generative/Muffin/commit/06a83945bdb5fd10dd4fa91edc296786d3d9e657))
* **frontend:** settings tab loader must resolve to void for the strict build ([3e61561](https://github.com/IA-Generative/Muffin/commit/3e6156155e6dec61bd3d1cee044a1bba05896502))

## [0.19.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.19.0-rc.1...v0.19.0-rc.2) (2026-10-21)


### Features

* **chat:** suggest starter questions on a new conversation, answered from the stored QA pair ([d734320](https://github.com/IA-Generative/Muffin/commit/d73432039a0c9e1a6b9eadbd623b7c3c42128e13))

## [0.19.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.19.0-rc...v0.19.0-rc.1) (2026-10-21)


### Features

* **collections:** rebuild a collection's search index blue/green on an embedding model change ([deb7e3e](https://github.com/IA-Generative/Muffin/commit/deb7e3efceb54cebf6ab5c319e001aafb9b03335))


### Bug Fixes

* **frontend:** settings tab loader must resolve to void for the strict build ([d2385c7](https://github.com/IA-Generative/Muffin/commit/d2385c7e49b3148973531e7928289271135f3d84))

## [0.19.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.18.0...v0.19.0-rc) (2026-10-21)


### Features

* **documents:** refresh URL documents on a schedule, reindexing only when the page changed ([f1fd6d7](https://github.com/IA-Generative/Muffin/commit/f1fd6d7ce3c324e642b9875a9a77dcb6ef0555c8)), closes [#19](https://github.com/IA-Generative/Muffin/issues/19)
* **evaluation:** add golden QA pairs, kept out of the retriever, to measure it fairly ([958bd6d](https://github.com/IA-Generative/Muffin/commit/958bd6d4323a97c3d089f344a365618c6a483ed5))


### Bug Fixes

* **collections:** import ZIPs of any size, streamed to storage and extracted member by member ([73463c5](https://github.com/IA-Generative/Muffin/commit/73463c5dac9a57338ee279897fd63a9c28fd7470))
* **collections:** refuse a ZIP announcing too many entries before reading its directory ([a17ace0](https://github.com/IA-Generative/Muffin/commit/a17ace06bcbf93cf1061299711d40090fd276edf))

## [0.18.0](https://github.com/IA-Generative/Muffin/compare/v0.17.0...v0.18.0) (2026-10-21)


### Features

* **agent:** answer questions about using the application from a user guide ([77db4e6](https://github.com/IA-Generative/Muffin/commit/77db4e6187496230020ccad0fe9a5a100f81d6a4)), closes [#251](https://github.com/IA-Generative/Muffin/issues/251)
* **agent:** tell the agent it can edit documents, and let it create Markdown ones ([bcaf39e](https://github.com/IA-Generative/Muffin/commit/bcaf39e733bfec3b4f0415547727c74adaf3e63f))
* **documents:** compare a replacement with the current version before validating it ([00319e0](https://github.com/IA-Generative/Muffin/commit/00319e0e77daa11b90bee1147d229674d8ff4d69))


### Bug Fixes

* **security:** clear the Trivy alerts and make the CI fail on fixable critical ones ([2d3bc45](https://github.com/IA-Generative/Muffin/commit/2d3bc459a6624efbd11807ce2c0be45e7b78aae9))

## [0.18.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.18.0-rc...v0.18.0-rc.1) (2026-10-21)


### Features

* **agent:** answer questions about using the application from a user guide ([f862f36](https://github.com/IA-Generative/Muffin/commit/f862f36957c93ea8d957d88fcce3f602cf9b9a12)), closes [#251](https://github.com/IA-Generative/Muffin/issues/251)

## [0.18.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.17.1-rc...v0.18.0-rc) (2026-10-21)


### Features

* **agent:** tell the agent it can edit documents, and let it create Markdown ones ([b7ff2a0](https://github.com/IA-Generative/Muffin/commit/b7ff2a001d21ef88fe57cc4674cb09e3c5fe4884))
* **documents:** compare a replacement with the current version before validating it ([1597718](https://github.com/IA-Generative/Muffin/commit/1597718c8c75ba0366465c1a78131c2cc40e72e4))

## [0.17.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.17.0...v0.17.1-rc) (2026-10-21)


### Bug Fixes

* **security:** clear the Trivy alerts and make the CI fail on fixable critical ones ([484734d](https://github.com/IA-Generative/Muffin/commit/484734d9dd2aa46ac73689cd5473e9c84f8109f2))

## [0.17.0](https://github.com/IA-Generative/Muffin/compare/v0.16.0...v0.17.0) (2026-10-21)


### Features

* **usage:** record every LLM call and show my consumption and everyone's to admins ([9be838a](https://github.com/IA-Generative/Muffin/commit/9be838a1fc03f7fd4142ed71657edd0974ea28b0))

## [0.17.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.16.0...v0.17.0-rc) (2026-10-21)


### Features

* **usage:** record every LLM call and show my consumption and everyone's to admins ([52b1da6](https://github.com/IA-Generative/Muffin/commit/52b1da65ae9cbbbcb0f7a28a01fdff6036c42c17))

## [0.16.0](https://github.com/IA-Generative/Muffin/compare/v0.15.1...v0.16.0) (2026-10-21)


### Features

* **frontend:** offer the user's own groups when sharing a collection ([3a261c1](https://github.com/IA-Generative/Muffin/commit/3a261c1fd30695da3946bea7a1f52f8c980ba6a8))


### Bug Fixes

* **frontend:** compact the settings carousel controls and explain them in tooltips ([7ef265d](https://github.com/IA-Generative/Muffin/commit/7ef265de1100dab3d0afb6f7fd98d1c3017f607c))

## [0.16.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.15.2-rc...v0.16.0-rc) (2026-10-21)


### Features

* **frontend:** offer the user's own groups when sharing a collection ([d4d6664](https://github.com/IA-Generative/Muffin/commit/d4d66643d3f83076640c3738482147111ce9bbf0))

## [0.15.2-rc](https://github.com/IA-Generative/Muffin/compare/v0.15.1...v0.15.2-rc) (2026-10-21)


### Bug Fixes

* **frontend:** compact the settings carousel controls and explain them in tooltips ([b1fd330](https://github.com/IA-Generative/Muffin/commit/b1fd330936f2811722c2d945d8b54e0521086c31))

## [0.15.1](https://github.com/IA-Generative/Muffin/compare/v0.15.0...v0.15.1) (2026-10-21)


### Bug Fixes

* **collections:** show documents to every reader and count them on the cards ([e75c24f](https://github.com/IA-Generative/Muffin/commit/e75c24f54c45b36f2f71e31b3281834b5b965b65))
* **frontend:** give collection cards a fixed size and truncate their text ([a1709ff](https://github.com/IA-Generative/Muffin/commit/a1709ff6e5dbc183954a7a5d0d12a34c60b07613))
* **frontend:** show collection settings as a carousel with required and optional sections ([17437f1](https://github.com/IA-Generative/Muffin/commit/17437f1e01efa63d9c62bc0cf324ed434c240b75))

## [0.15.1-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.15.1-rc.1...v0.15.1-rc.2) (2026-10-21)


### Bug Fixes

* **frontend:** show collection settings as a carousel with required and optional sections ([89157dd](https://github.com/IA-Generative/Muffin/commit/89157ddbb6a4e71bb5bd52937bdb5f026aa0452e))

## [0.15.1-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.15.1-rc...v0.15.1-rc.1) (2026-10-21)


### Bug Fixes

* **collections:** show documents to every reader and count them on the cards ([76d4b3d](https://github.com/IA-Generative/Muffin/commit/76d4b3d58b9afc8288d2bdceedd24488ad81377d))

## [0.15.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.15.0...v0.15.1-rc) (2026-10-21)


### Bug Fixes

* **frontend:** give collection cards a fixed size and truncate their text ([4e80b43](https://github.com/IA-Generative/Muffin/commit/4e80b439acffcd62e92490044648df0e10c34f97))

## [0.15.0](https://github.com/IA-Generative/Muffin/compare/v0.14.4...v0.15.0) (2026-10-20)


### Features

* **agent:** route sub-collections flat on their descriptions ([face975](https://github.com/IA-Generative/Muffin/commit/face97521f25bebceeca2a97b91d3fdb155a389a)), closes [#233](https://github.com/IA-Generative/Muffin/issues/233)
* **agent:** route through the sub-collection tree within a budget ([fe14848](https://github.com/IA-Generative/Muffin/commit/fe14848b5eb06239ba933eeac76d437d4d5344fd)), closes [#219](https://github.com/IA-Generative/Muffin/issues/219)
* **chat:** pin a collection with its sub-collections, cite with paths ([d7460d1](https://github.com/IA-Generative/Muffin/commit/d7460d18d811fe8a1375b6e6276b5486b5f837b9)), closes [#220](https://github.com/IA-Generative/Muffin/issues/220)
* **collections:** add parent/child hierarchy for sub-collections ([6ab0c16](https://github.com/IA-Generative/Muffin/commit/6ab0c16d81019883784879a5dd291b3256f5ab6f)), closes [#214](https://github.com/IA-Generative/Muffin/issues/214)
* **collections:** expose sub-collections through the API ([3d95b6c](https://github.com/IA-Generative/Muffin/commit/3d95b6cc539d3c60b2fb0d16372ba49885a735df)), closes [#215](https://github.com/IA-Generative/Muffin/issues/215)
* **collections:** import a ZIP as a collection and its sub-collections ([33636a6](https://github.com/IA-Generative/Muffin/commit/33636a67313508b5b6fafd485e9bd9b3b8ea7f93)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **collections:** roll up a parent's description from its sub-collections ([dee1e73](https://github.com/IA-Generative/Muffin/commit/dee1e7311840872a7232ca499b0a394fcbf47d83)), closes [#218](https://github.com/IA-Generative/Muffin/issues/218)
* **collections:** suggest where to attach a collection imported from a ZIP ([3d7bd04](https://github.com/IA-Generative/Muffin/commit/3d7bd040b08be3a50c502db6b128a8752a097d2a)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **frontend:** browse and manage sub-collections ([056de05](https://github.com/IA-Generative/Muffin/commit/056de05d5cad67a95a24251525ae0d1dd166e536)), closes [#221](https://github.com/IA-Generative/Muffin/issues/221)
* **frontend:** import ZIPs and attach the collections they create ([6bffa39](https://github.com/IA-Generative/Muffin/commit/6bffa397e91417b724fb5848278269e9932aad3c)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **search:** opt-in search across a collection's sub-collections ([66dfbb3](https://github.com/IA-Generative/Muffin/commit/66dfbb3fafbd66f4ca68e31ec9128b05c77a822e)), closes [#217](https://github.com/IA-Generative/Muffin/issues/217)
* **sharing:** inherit read access down the sub-collection tree ([1bb810e](https://github.com/IA-Generative/Muffin/commit/1bb810e655113f464b915db5f751b7e66e5d4354)), closes [#216](https://github.com/IA-Generative/Muffin/issues/216)

## [0.15.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.14.4...v0.15.0-rc) (2026-10-20)


### Features

* **agent:** route sub-collections flat on their descriptions ([6a0b887](https://github.com/IA-Generative/Muffin/commit/6a0b88745a5bcc43108092df42dd50e646e60c31)), closes [#233](https://github.com/IA-Generative/Muffin/issues/233)
* **agent:** route through the sub-collection tree within a budget ([5e1ff78](https://github.com/IA-Generative/Muffin/commit/5e1ff786fec1d3e135a5c36ad9ce64721d3b6dfd)), closes [#219](https://github.com/IA-Generative/Muffin/issues/219)
* **chat:** pin a collection with its sub-collections, cite with paths ([aa2f8d5](https://github.com/IA-Generative/Muffin/commit/aa2f8d5e7c84e0fd57679df1b71490f65c814701)), closes [#220](https://github.com/IA-Generative/Muffin/issues/220)
* **collections:** add parent/child hierarchy for sub-collections ([e756619](https://github.com/IA-Generative/Muffin/commit/e756619d39553ec91e78ddbd72d81fb9ec44b9ba)), closes [#214](https://github.com/IA-Generative/Muffin/issues/214)
* **collections:** expose sub-collections through the API ([e0b6739](https://github.com/IA-Generative/Muffin/commit/e0b67390628a3542353df41fcd1a4efba054e956)), closes [#215](https://github.com/IA-Generative/Muffin/issues/215)
* **collections:** import a ZIP as a collection and its sub-collections ([ae2a531](https://github.com/IA-Generative/Muffin/commit/ae2a5318ccf1029b6b974c11b06fc24d750efe0e)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **collections:** roll up a parent's description from its sub-collections ([743f1ee](https://github.com/IA-Generative/Muffin/commit/743f1ee1bfec73b59e9e33fe1a73e8dcff50b521)), closes [#218](https://github.com/IA-Generative/Muffin/issues/218)
* **collections:** suggest where to attach a collection imported from a ZIP ([4b188e2](https://github.com/IA-Generative/Muffin/commit/4b188e24d47f3f18d77dba437dabd365142e201b)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **frontend:** browse and manage sub-collections ([5200c01](https://github.com/IA-Generative/Muffin/commit/5200c01730cbc9e1641eceae43e00300321c5bf3)), closes [#221](https://github.com/IA-Generative/Muffin/issues/221)
* **frontend:** import ZIPs and attach the collections they create ([86dd512](https://github.com/IA-Generative/Muffin/commit/86dd512942ed1610adafb58540fad23470e64702)), closes [#223](https://github.com/IA-Generative/Muffin/issues/223)
* **search:** opt-in search across a collection's sub-collections ([df046d2](https://github.com/IA-Generative/Muffin/commit/df046d239e0c38554f242f1bec5e09cad8976b8a)), closes [#217](https://github.com/IA-Generative/Muffin/issues/217)
* **sharing:** inherit read access down the sub-collection tree ([6ab3616](https://github.com/IA-Generative/Muffin/commit/6ab36165c56d10e539baee3e22a9df528d993e39)), closes [#216](https://github.com/IA-Generative/Muffin/issues/216)

## [0.14.4](https://github.com/IA-Generative/Muffin/compare/v0.14.3...v0.14.4) (2026-10-20)


### Bug Fixes

* **chart:** set ingress class and routes, add resources to the cnpg cluster ([ecd6d9d](https://github.com/IA-Generative/Muffin/commit/ecd6d9d3efbcd611241a45b75ec07eabd20e6627))

## [0.14.3](https://github.com/IA-Generative/Muffin/compare/v0.14.2...v0.14.3) (2026-10-20)


### Bug Fixes

* **chart:** parametrize project and vault env through global values ([b962a9f](https://github.com/IA-Generative/Muffin/commit/b962a9f4d78777824b3ff9d792bec6e6be64bf3c))

## [0.14.3-rc](https://github.com/IA-Generative/Muffin/compare/v0.14.2...v0.14.3-rc) (2026-10-20)


### Bug Fixes

* **chart:** parametrize project and vault env through global values ([bcd7493](https://github.com/IA-Generative/Muffin/commit/bcd7493882471946fbddb2ddfaf3b1eb04a73b65))

## [0.14.2](https://github.com/IA-Generative/Muffin/compare/v0.14.1...v0.14.2) (2026-10-09)


### Bug Fixes

* **chart:** point image repositories to exploration/muffin-&lt;service&gt; ([6aab7e7](https://github.com/IA-Generative/Muffin/commit/6aab7e7bc2d3b581cb571c26cebc8e7580576bc5))

## [0.14.2-rc](https://github.com/IA-Generative/Muffin/compare/v0.14.1...v0.14.2-rc) (2026-10-09)


### Bug Fixes

* **chart:** point image repositories to exploration/muffin-&lt;service&gt; ([5517e3e](https://github.com/IA-Generative/Muffin/commit/5517e3ea5b8cce0ae762beee5d20c7ae780d13fb))

## [0.14.1](https://github.com/IA-Generative/Muffin/compare/v0.14.0...v0.14.1) (2026-10-09)


### Bug Fixes

* **ci:** name every image muffin/&lt;service&gt; ([b662221](https://github.com/IA-Generative/Muffin/commit/b66222118415e90d9580aa52cda2b50338386773))
* **ci:** stop chart-testing from requiring a chart version bump in PRs ([7d795e8](https://github.com/IA-Generative/Muffin/commit/7d795e8570b0b0bc83ac0eace3f566b46fbaa449))
* **helm:** run the migration job as a hook without pulling busybox from docker.io ([448594c](https://github.com/IA-Generative/Muffin/commit/448594c6c9a85d12df765a0cd967172df430e595))
* **helm:** write the wait-for-postgres script as a block scalar ([0359ae0](https://github.com/IA-Generative/Muffin/commit/0359ae0ab1c2c2a0f9efcb54177462ac90b92aa1))

## [0.14.1-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.14.1-rc...v0.14.1-rc.1) (2026-10-09)


### Bug Fixes

* **ci:** name every image muffin/&lt;service&gt; ([3f4d9cd](https://github.com/IA-Generative/Muffin/commit/3f4d9cd3d5d42420cda526cf6c913f74c2e987d0))

## [0.14.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.14.0...v0.14.1-rc) (2026-10-09)


### Bug Fixes

* **ci:** stop chart-testing from requiring a chart version bump in PRs ([3a558f7](https://github.com/IA-Generative/Muffin/commit/3a558f779a6e06607d66ee7aeee2f9fadce418ba))
* **helm:** run the migration job as a hook without pulling busybox from docker.io ([cac438a](https://github.com/IA-Generative/Muffin/commit/cac438ae8ac99c2885f62944dc1ff630fd6d3233))
* **helm:** write the wait-for-postgres script as a block scalar ([4da41fc](https://github.com/IA-Generative/Muffin/commit/4da41fc981bef30078e9f5d74207ed9ef9e69abb))

## [0.14.0](https://github.com/IA-Generative/Muffin/compare/v0.13.0...v0.14.0) (2026-10-08)


### Features

* **agent:** delegate the edit of a living document from the chat ([416f2d2](https://github.com/IA-Generative/Muffin/commit/416f2d227128a36933249c389af02748c18cc82a)), closes [#171](https://github.com/IA-Generative/Muffin/issues/171)
* **document_edit:** add the Markdown applier and the editing agent ([42e2d33](https://github.com/IA-Generative/Muffin/commit/42e2d33566331129742b03afda7a6c10f9709588)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)
* **document_edit:** typed edit operations and an in-place ODT applier ([ee2d430](https://github.com/IA-Generative/Muffin/commit/ee2d4305d1991e1d7ee9243183bbaab351f2793b)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)
* **documents:** add the edit draft lifecycle with a PDF preview and image insertion ([57fe674](https://github.com/IA-Generative/Muffin/commit/57fe6741198d0c794a80fde303506c08a389d18d)), closes [#169](https://github.com/IA-Generative/Muffin/issues/169)
* **documents:** download living document revisions and create Markdown from scratch ([7226b68](https://github.com/IA-Generative/Muffin/commit/7226b6887ef70e366c32f45b8691c6cae35f7de2)), closes [#172](https://github.com/IA-Generative/Muffin/issues/172)
* **documents:** living documents with revisions and single-document reindex ([42aa742](https://github.com/IA-Generative/Muffin/commit/42aa742af01dd7212ce8ce26a3bc676488679381)), closes [#166](https://github.com/IA-Generative/Muffin/issues/166)
* **documents:** soft edit lock and revision check for living documents ([afe40fd](https://github.com/IA-Generative/Muffin/commit/afe40fdfdb797d7283efd3c0c52edf895206bf40)), closes [#170](https://github.com/IA-Generative/Muffin/issues/170)
* **frontend:** add the edit proposal UI for living documents ([6b811c6](https://github.com/IA-Generative/Muffin/commit/6b811c6a92067c3fa5c0c98f6d9241ff6994f3fa)), closes [#169](https://github.com/IA-Generative/Muffin/issues/169)
* **frontend:** living documents UI with revision history and edit lock ([2693967](https://github.com/IA-Generative/Muffin/commit/2693967950ea7ed692f33a6065fca4819423dccd)), closes [#172](https://github.com/IA-Generative/Muffin/issues/172)
* **worker:** add the document_edit worker skeleton ([6862cc5](https://github.com/IA-Generative/Muffin/commit/6862cc558f10cc38f234ad2828acbe6ec0df8738)), closes [#167](https://github.com/IA-Generative/Muffin/issues/167)
* **worker:** index Markdown files as a single page without liteparse ([259c637](https://github.com/IA-Generative/Muffin/commit/259c637083714caca3f3cfba6da7600df904cba5))


### Bug Fixes

* **document_edit:** keep the agent from dropping footnotes and faking list edits ([b98b3ee](https://github.com/IA-Generative/Muffin/commit/b98b3ee958e04b57fe0a52d852ccec8c3ef0fc49)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)

## [0.14.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.14.0-rc...v0.14.0-rc.1) (2026-10-08)


### Features

* **agent:** delegate the edit of a living document from the chat ([8988cce](https://github.com/IA-Generative/Muffin/commit/8988cce75f6db19c4547a26fb11cba21c028a21c)), closes [#171](https://github.com/IA-Generative/Muffin/issues/171)
* **document_edit:** add the Markdown applier and the editing agent ([60d5fc6](https://github.com/IA-Generative/Muffin/commit/60d5fc6f0e7eb5e6cea697632f69e9d396e50ab5)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)
* **document_edit:** typed edit operations and an in-place ODT applier ([320aeb2](https://github.com/IA-Generative/Muffin/commit/320aeb23ffc13b80ccdbd3e94c16692c1cb2e215)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)
* **documents:** add the edit draft lifecycle with a PDF preview and image insertion ([9d330f6](https://github.com/IA-Generative/Muffin/commit/9d330f67a2769ca1565c23375a8713b864c42c60)), closes [#169](https://github.com/IA-Generative/Muffin/issues/169)
* **frontend:** add the edit proposal UI for living documents ([deba37a](https://github.com/IA-Generative/Muffin/commit/deba37ad9a98f8c73d52bafac6443bfe51a8e094)), closes [#169](https://github.com/IA-Generative/Muffin/issues/169)


### Bug Fixes

* **document_edit:** keep the agent from dropping footnotes and faking list edits ([2ed64c1](https://github.com/IA-Generative/Muffin/commit/2ed64c12ba0a9ab1caf10621ca6fd2093b75becc)), closes [#168](https://github.com/IA-Generative/Muffin/issues/168)

## [0.14.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.13.0...v0.14.0-rc) (2026-10-08)


### Features

* **documents:** download living document revisions and create Markdown from scratch ([584b276](https://github.com/IA-Generative/Muffin/commit/584b276d0badf5e38558e7ba43eb3fe67d39b516)), closes [#172](https://github.com/IA-Generative/Muffin/issues/172)
* **documents:** living documents with revisions and single-document reindex ([08658c5](https://github.com/IA-Generative/Muffin/commit/08658c5221bd339f61b769a7cae5afa0dd1abaf6)), closes [#166](https://github.com/IA-Generative/Muffin/issues/166)
* **documents:** soft edit lock and revision check for living documents ([ecc55d7](https://github.com/IA-Generative/Muffin/commit/ecc55d75603e0bd446c11d822391ed5bffa1bfee)), closes [#170](https://github.com/IA-Generative/Muffin/issues/170)
* **frontend:** living documents UI with revision history and edit lock ([bb9c317](https://github.com/IA-Generative/Muffin/commit/bb9c3172dca63fd0292eaeb033270c0db53c1465)), closes [#172](https://github.com/IA-Generative/Muffin/issues/172)
* **worker:** add the document_edit worker skeleton ([dcc2751](https://github.com/IA-Generative/Muffin/commit/dcc2751f96818b9dbe56a7f0fd313d5617054f62)), closes [#167](https://github.com/IA-Generative/Muffin/issues/167)
* **worker:** index Markdown files as a single page without liteparse ([184ebc6](https://github.com/IA-Generative/Muffin/commit/184ebc608aff5e4cd358a28c93c338d67ff037b4))

## [0.13.0](https://github.com/IA-Generative/Muffin/compare/v0.12.1...v0.13.0) (2026-09-29)


### Features

* **frontend:** animate the "how it works" process diagram ([8886045](https://github.com/IA-Generative/Muffin/commit/8886045d23e0530bf229354257b5e097d4f5dfbe))
* **frontend:** modernize landing page with more content ([b5fd778](https://github.com/IA-Generative/Muffin/commit/b5fd778a285d96f3e4085ac9f48f0b126749eb02))

## [0.13.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.12.1...v0.13.0-rc) (2026-09-29)


### Features

* **frontend:** animate the "how it works" process diagram ([5983ca7](https://github.com/IA-Generative/Muffin/commit/5983ca7212b9482ce01f2ecae3d4e96137be5cea))
* **frontend:** modernize landing page with more content ([83f43f3](https://github.com/IA-Generative/Muffin/commit/83f43f3ad48742aab32b03a644869e1bb88f96a5))

## [0.12.1](https://github.com/IA-Generative/Muffin/compare/v0.12.0...v0.12.1) (2026-09-25)


### Bug Fixes

* **chart:** empty className for ingress ([cbd477b](https://github.com/IA-Generative/Muffin/commit/cbd477b0fa2f0e4a005e59bfa7bff1d4561a1019))

## [0.12.0](https://github.com/IA-Generative/Muffin/compare/v0.11.0...v0.12.0) (2026-09-24)


### Features

* landing page ([6bfcd9d](https://github.com/IA-Generative/Muffin/commit/6bfcd9df8b04980f008b044d8ffb3d774f7f3780))

## [0.11.0](https://github.com/IA-Generative/Muffin/compare/v0.10.0...v0.11.0) (2026-09-22)


### Features

* **reports:** signaler un bug ou une idée depuis le menu utilisateur ([7bb4c16](https://github.com/IA-Generative/Muffin/commit/7bb4c16a2e63731e1aaa54c6802bfd82f899b531))


### Code Refactoring

* **admin:** séparer les outils admin en pages distinctes ([090467b](https://github.com/IA-Generative/Muffin/commit/090467b4b47a51b5f23b5b396c6141969ac1bd2c))

## [0.11.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.10.0...v0.11.0-rc) (2026-09-22)


### Features

* **reports:** signaler un bug ou une idée depuis le menu utilisateur ([9697f65](https://github.com/IA-Generative/Muffin/commit/9697f65442d3e80815c4f725fd9b5740612580ad))


### Code Refactoring

* **admin:** séparer les outils admin en pages distinctes ([9df55ba](https://github.com/IA-Generative/Muffin/commit/9df55ba6320de98ade2e4b7893946a71cf15e790))

## [0.10.0](https://github.com/IA-Generative/Muffin/compare/v0.9.0...v0.10.0) (2026-09-22)


### Features

* **cgu:** mandatory, versioned CGU acceptance gate ([d74bc89](https://github.com/IA-Generative/Muffin/commit/d74bc89ce0d30050329b9ae71cf8e389e5f7bdd9))
* **collections:** header de fiche collection plus aéré ([a2c132f](https://github.com/IA-Generative/Muffin/commit/a2c132f977f49b3f9c9240cb7b39c84cfe406f27))
* **collections:** hiérarchiser les onglets de la fiche collection ([a23e775](https://github.com/IA-Generative/Muffin/commit/a23e7752d5608afa8e99bd048b1b02b63d74e6e1))
* **collections:** moderniser la fiche collection ([e8261df](https://github.com/IA-Generative/Muffin/commit/e8261dfa4854d4e635f579a2815a9b03c58fb4d2))
* **onboarding:** guided tutorial for new users ([e8d5d52](https://github.com/IA-Generative/Muffin/commit/e8d5d521889e7023dcf513e0769f35d9fcd50844))

## [0.10.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.9.0...v0.10.0-rc) (2026-09-22)


### Features

* **cgu:** mandatory, versioned CGU acceptance gate ([ee368a8](https://github.com/IA-Generative/Muffin/commit/ee368a8459bb284ffa3ed8cd3ac198ad1a6367bd))
* **collections:** header de fiche collection plus aéré ([bfd143c](https://github.com/IA-Generative/Muffin/commit/bfd143c347eec1930150d9fbbaffd759ddbdefab))
* **collections:** hiérarchiser les onglets de la fiche collection ([40491d4](https://github.com/IA-Generative/Muffin/commit/40491d4f15206586c137514a7bc65db3ec7bf655))
* **collections:** moderniser la fiche collection ([7a872b7](https://github.com/IA-Generative/Muffin/commit/7a872b7c79a0d74e3ae51da40e1dca1c827ce87a))
* **onboarding:** guided tutorial for new users ([d06a724](https://github.com/IA-Generative/Muffin/commit/d06a72457e8c86feab3922d23398cd63a033ea8d))

## [0.9.0](https://github.com/IA-Generative/Muffin/compare/v0.8.0...v0.9.0) (2026-09-22)


### Features

* **agent:** index collection descriptions in Meilisearch, use it to pre-filter VDB routing ([68763c0](https://github.com/IA-Generative/Muffin/commit/68763c09c4b5ac2b261e1c5f238f7a028bafd931))
* **conv-files:** auto-pin the conversation's temporary collection into new runs ([3a4ab3d](https://github.com/IA-Generative/Muffin/commit/3a4ab3d4dfe10e201004dcf16b2838df14f2aacc))
* **conv-files:** repository + service for the temporary collection ([#89](https://github.com/IA-Generative/Muffin/issues/89)) ([f28a631](https://github.com/IA-Generative/Muffin/commit/f28a631a7d4290753a1b65639575531d755947df))
* **conv-files:** rest endpoints for conversation documents ([#90](https://github.com/IA-Generative/Muffin/issues/90)) ([50563d6](https://github.com/IA-Generative/Muffin/commit/50563d62f8cad23d31d8064de4c53bb8a666cba8))
* **conv-files:** suggest filing conversation uploads into a permanent collection ([28c0c94](https://github.com/IA-Generative/Muffin/commit/28c0c94e735be09e9a24cf3645f4c3aea82f230d))
* **conv-files:** temporary collection model + migration ([#88](https://github.com/IA-Generative/Muffin/issues/88)) ([4133fc2](https://github.com/IA-Generative/Muffin/commit/4133fc21ea2526361b140756c98d2c8219a93ffe))
* **conv-files:** upload files directly from the chat composer ([a756892](https://github.com/IA-Generative/Muffin/commit/a7568920550f3c38cad559c86eddd712e454abac))
* **ui:** show the app version in the user menu, linking to the changelog ([0e420ba](https://github.com/IA-Generative/Muffin/commit/0e420bac3a7bb27836b9df4baacfa9d217f6c51f))
* **ui:** show the current release's own notes in a modal, not the full changelog ([e8b3d23](https://github.com/IA-Generative/Muffin/commit/e8b3d23066f5459f85b5845995ffbc14bdbb12c4))


### Code Refactoring

* **agent:** drop the Postgres collection description embedding ([0fc7db2](https://github.com/IA-Generative/Muffin/commit/0fc7db2f493123e1f1d55c60e02a10e1233c3f46))

## [0.9.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.8.0...v0.9.0-rc) (2026-09-22)


### Features

* **agent:** index collection descriptions in Meilisearch, use it to pre-filter VDB routing ([49e0a90](https://github.com/IA-Generative/Muffin/commit/49e0a9023947a506b5b0047c1396d644255557bb))
* **conv-files:** auto-pin the conversation's temporary collection into new runs ([87d727f](https://github.com/IA-Generative/Muffin/commit/87d727fad57790716f2ae7dda6fc3f6a5ab8ebd0))
* **conv-files:** repository + service for the temporary collection ([#89](https://github.com/IA-Generative/Muffin/issues/89)) ([b45a2ca](https://github.com/IA-Generative/Muffin/commit/b45a2ca4f354bd27b28b6e7bce27a598777183f8))
* **conv-files:** rest endpoints for conversation documents ([#90](https://github.com/IA-Generative/Muffin/issues/90)) ([7e401f5](https://github.com/IA-Generative/Muffin/commit/7e401f565f8c12a67a75961cdd74da386efaae34))
* **conv-files:** suggest filing conversation uploads into a permanent collection ([577440b](https://github.com/IA-Generative/Muffin/commit/577440bcacced8035eb760eb67d58bfe801650ea))
* **conv-files:** temporary collection model + migration ([#88](https://github.com/IA-Generative/Muffin/issues/88)) ([366a975](https://github.com/IA-Generative/Muffin/commit/366a97502ac7a53dfd7a84c8188bbc30e32cb1dc))
* **conv-files:** upload files directly from the chat composer ([6e76a98](https://github.com/IA-Generative/Muffin/commit/6e76a9852aa052f7282a07a496b3d23b319db999))
* **ui:** show the app version in the user menu, linking to the changelog ([dd62c0f](https://github.com/IA-Generative/Muffin/commit/dd62c0f5ed1bbee68ed4f47410393edda60fefe7))
* **ui:** show the current release's own notes in a modal, not the full changelog ([b0aae93](https://github.com/IA-Generative/Muffin/commit/b0aae93a7580000cc6747590a1859caafa743dd7))


### Code Refactoring

* **agent:** drop the Postgres collection description embedding ([035bc41](https://github.com/IA-Generative/Muffin/commit/035bc411aba3e629f3f3ad9f8e799d7144cb2abc))

## [0.8.0](https://github.com/IA-Generative/Muffin/compare/v0.7.5...v0.8.0) (2026-09-21)


### Features

* **a11y:** read assistant answers aloud (text-to-speech) ([#111](https://github.com/IA-Generative/Muffin/issues/111)) ([a77eefa](https://github.com/IA-Generative/Muffin/commit/a77eefaf85d427c45994eeba6fb62ed9fe92d599))
* **a11y:** voice dictation in the chat composer ([#108](https://github.com/IA-Generative/Muffin/issues/108)) ([85db72e](https://github.com/IA-Generative/Muffin/commit/85db72e14d1c84b5fb439598c74ef17090f14e98))
* **agent:** identity node, answers 'who are you' without searching ([#99](https://github.com/IA-Generative/Muffin/issues/99)) ([ab2f77c](https://github.com/IA-Generative/Muffin/commit/ab2f77c1c693ec05303fc0ad427490a332f31ad5))
* **agent:** suggest enabling web search when knowledge bases fall short ([#95](https://github.com/IA-Generative/Muffin/issues/95)) ([e33fcd3](https://github.com/IA-Generative/Muffin/commit/e33fcd3d6d6711823047f9c4f111d74297cc890f))
* **prompts:** version the agent's system prompts, admin-editable ([4d1c4eb](https://github.com/IA-Generative/Muffin/commit/4d1c4eb05ac69f489a2e4931ae6738bba6297071))


### Bug Fixes

* **frontend:** declare SpeechRecognition types explicitly ([b41379a](https://github.com/IA-Generative/Muffin/commit/b41379a134959cd3b50f75a98f815dfb997f4eef))
* **worker/document_process:** update DuckDB extension tests for lazy LOAD ([c7839d4](https://github.com/IA-Generative/Muffin/commit/c7839d4da0434ff0b6faa3ccb4ee46ac732d2a33))


### Code Refactoring

* **admin:** carousel + version dropdown for prompt editing ([8fcc964](https://github.com/IA-Generative/Muffin/commit/8fcc964e88f4c8f438075ddc9530e9e23122a9a5))

## [0.8.0-rc.4](https://github.com/IA-Generative/Muffin/compare/v0.8.0-rc.3...v0.8.0-rc.4) (2026-09-21)


### Features

* **a11y:** read assistant answers aloud (text-to-speech) ([#111](https://github.com/IA-Generative/Muffin/issues/111)) ([23dcc05](https://github.com/IA-Generative/Muffin/commit/23dcc057ae7878eb33b4a1e9fd0cb8800c8b57ca))

## [0.8.0-rc.3](https://github.com/IA-Generative/Muffin/compare/v0.8.0-rc.2...v0.8.0-rc.3) (2026-09-21)


### Features

* **a11y:** voice dictation in the chat composer ([#108](https://github.com/IA-Generative/Muffin/issues/108)) ([f158ffc](https://github.com/IA-Generative/Muffin/commit/f158ffcbdd046fadf517f770bddf8d73eef1548a))


### Bug Fixes

* **frontend:** declare SpeechRecognition types explicitly ([9513b68](https://github.com/IA-Generative/Muffin/commit/9513b68d20461166ea21270599b0f4eefdec7215))

## [0.8.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.8.0-rc.1...v0.8.0-rc.2) (2026-09-21)


### Features

* **agent:** suggest enabling web search when knowledge bases fall short ([#95](https://github.com/IA-Generative/Muffin/issues/95)) ([1918456](https://github.com/IA-Generative/Muffin/commit/19184565c259a0dc6fbcbc5523c2ffb815f6809e))

## [0.8.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.8.0-rc...v0.8.0-rc.1) (2026-09-21)


### Features

* **agent:** identity node, answers 'who are you' without searching ([#99](https://github.com/IA-Generative/Muffin/issues/99)) ([d39e20a](https://github.com/IA-Generative/Muffin/commit/d39e20aa498c28ba0d248a4fe1179a89415adf8f))

## [0.8.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.7.6-rc...v0.8.0-rc) (2026-09-21)


### Features

* **prompts:** version the agent's system prompts, admin-editable ([4414796](https://github.com/IA-Generative/Muffin/commit/441479682c734d1713e12857a19934e3fd49174c))


### Code Refactoring

* **admin:** carousel + version dropdown for prompt editing ([1889c8f](https://github.com/IA-Generative/Muffin/commit/1889c8fbd38156781798aa8d09511790484adcd5))

## [0.7.6-rc](https://github.com/IA-Generative/Muffin/compare/v0.7.5...v0.7.6-rc) (2026-09-21)


### Bug Fixes

* **worker/document_process:** update DuckDB extension tests for lazy LOAD ([2846cd2](https://github.com/IA-Generative/Muffin/commit/2846cd25e3ac746b173bedf73e17c2704d4008e8))

## [0.7.5](https://github.com/IA-Generative/Muffin/compare/v0.7.4...v0.7.5) (2026-09-21)


### Bug Fixes

* **frontend:** use DSFR favicon and set tab title to Muffin ([02feb3f](https://github.com/IA-Generative/Muffin/commit/02feb3fd062c6a79c2e97be7aa137bdae7e8dd9b))
* pre-install DuckDB extensions in Docker to fix readOnlyRootFilesystem crash ([b528bcb](https://github.com/IA-Generative/Muffin/commit/b528bcb6b30ccff3a5374af43188d88a0168bdde))
* **vector-store:** tolerate Meilisearch dropping the vectorStore experimental flag ([a8ddebb](https://github.com/IA-Generative/Muffin/commit/a8ddebb5cb79bb895057216401a6c7b9af3f7760))

## [0.7.4](https://github.com/IA-Generative/Muffin/compare/v0.7.3...v0.7.4) (2026-09-21)


### Bug Fixes

* **auth:** make frontend/backend public URLs overridable for prod deployments ([9244448](https://github.com/IA-Generative/Muffin/commit/92444485cddd22df09f901e3dcccc44a92437df2))

## [0.7.3](https://github.com/IA-Generative/Muffin/compare/v0.7.2...v0.7.3) (2026-09-20)


### Bug Fixes

* **ci:** update searxng helm repo URL in ct.yaml and cd.yml ([5ea87c8](https://github.com/IA-Generative/Muffin/commit/5ea87c8499ab8fe4b0405ce096d38d51d4125f1a))
* **helm:** configure SearXNG to use existing Redis and fix permissions ([83db8b8](https://github.com/IA-Generative/Muffin/commit/83db8b833ac3a91b3581fd3a7b41fd26b4a8d2d8))
* **helm:** correct probes to prevent production restart loop ([52da607](https://github.com/IA-Generative/Muffin/commit/52da60767bde6bf9a50d42545f1dd7ec7db72553))

## [0.7.3-rc](https://github.com/IA-Generative/Muffin/compare/v0.7.2...v0.7.3-rc) (2026-09-20)


### Bug Fixes

* **helm:** configure SearXNG to use existing Redis and fix permissions ([5a62726](https://github.com/IA-Generative/Muffin/commit/5a62726cfb704ab2529a5b33803de419caab06bc))
* **helm:** correct probes to prevent production restart loop ([1b5c07b](https://github.com/IA-Generative/Muffin/commit/1b5c07b04582afd3783edbb1deeb47f316131715))

## [0.7.2](https://github.com/IA-Generative/Muffin/compare/v0.7.1...v0.7.2) (2026-09-20)


### Bug Fixes

* switch searxng chart to unknowniq repo v0.1.11 ([b62b72a](https://github.com/IA-Generative/Muffin/commit/b62b72a6c2fab70ebb1fc34f8693b9527a3b00fe))

## [0.7.2-rc](https://github.com/IA-Generative/Muffin/compare/v0.7.1...v0.7.2-rc) (2026-09-20)


### Bug Fixes

* switch searxng chart to unknowniq repo v0.1.11 ([c921d8d](https://github.com/IA-Generative/Muffin/commit/c921d8dbfdcc67792a3203e8fb566512e0d8242a))

## [0.7.1](https://github.com/IA-Generative/Muffin/compare/v0.7.0...v0.7.1) (2026-09-20)


### Bug Fixes

* make default aws variable name ([c7d9a94](https://github.com/IA-Generative/Muffin/commit/c7d9a94b0cfe2d84211c9352d46f2fdbb738a961))
* update agent_execution test assertions for latency/token kwargs ([cb7f24b](https://github.com/IA-Generative/Muffin/commit/cb7f24b1c35e5135d6be413a01294d5aad5cdd2e))

## [0.7.1-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.7.1-rc...v0.7.1-rc.1) (2026-09-20)


### Bug Fixes

* update agent_execution test assertions for latency/token kwargs ([2f14cd8](https://github.com/IA-Generative/Muffin/commit/2f14cd83c6b6d219db5714ca47d188b447726ccc))

## [0.7.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.7.0...v0.7.1-rc) (2026-09-20)


### Bug Fixes

* make default aws variable name ([3fee939](https://github.com/IA-Generative/Muffin/commit/3fee9394238664e7c83870d7bc06f496c1cb31ff))

## [0.7.0](https://github.com/IA-Generative/Muffin/compare/v0.6.0...v0.7.0) (2026-09-20)


### Features

* add tabular process ([a9fcc93](https://github.com/IA-Generative/Muffin/commit/a9fcc9397fc22db7858012b32761a6c7a63e603d))
* agent execution for tabular data ([a5053bc](https://github.com/IA-Generative/Muffin/commit/a5053bc3e030604b2ac4544a9b558b7c9ed52b25))
* head object ([8884420](https://github.com/IA-Generative/Muffin/commit/8884420845bc7b1358caf410b305fab935b48bbe))
* summarize tabular data ([e567441](https://github.com/IA-Generative/Muffin/commit/e5674414695a5590cad18b7d9c58bd801d6b7040))
* tabular ([8a908d2](https://github.com/IA-Generative/Muffin/commit/8a908d297fcc36095468c6599ce5ac8a1245dfb4))
* tabular analysis ([d3f9500](https://github.com/IA-Generative/Muffin/commit/d3f9500824c47dfb4f6819b036184f1d1a74602e))


### Bug Fixes

* loader tabular data ([159b124](https://github.com/IA-Generative/Muffin/commit/159b124cb3cbeac86f1df2e10bb5b3b0153b6914))
* separate tabular ([74466a9](https://github.com/IA-Generative/Muffin/commit/74466a964523e144f5684903f2b508777214ac2a))
* tabular query pipeline — planner selection, SQL null handling, markdown answers ([24efc9a](https://github.com/IA-Generative/Muffin/commit/24efc9ac299424806ac1f7f9d2e05c2f884e93d5))


### Code Refactoring

* tasks ([fedef4e](https://github.com/IA-Generative/Muffin/commit/fedef4e6a75350dc826256f5dcfd249f8cef677e))

## [0.7.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.6.0...v0.7.0-rc) (2026-09-20)


### Features

* add tabular process ([db3b4ca](https://github.com/IA-Generative/Muffin/commit/db3b4caf5f60c30d3e0cfadf5b7078a5136afe76))
* agent execution for tabular data ([2e55bb6](https://github.com/IA-Generative/Muffin/commit/2e55bb60f654adbb4e3c1e5dcb59160c8176e163))
* head object ([738ef82](https://github.com/IA-Generative/Muffin/commit/738ef8227a5779bd4f5c939aa0482e66a5cdaa95))
* summarize tabular data ([2416fb2](https://github.com/IA-Generative/Muffin/commit/2416fb297e4d2c9e1328afcaf15b2a06fba8e764))
* tabular ([222be3e](https://github.com/IA-Generative/Muffin/commit/222be3e84041f30646f316945a01008412f1c2c4))
* tabular analysis ([c4b2da1](https://github.com/IA-Generative/Muffin/commit/c4b2da1a3ada45d368b43700eb287877618718b1))


### Bug Fixes

* loader tabular data ([b8dc73f](https://github.com/IA-Generative/Muffin/commit/b8dc73ff239e24d018d6a7e7ab9634c840fb6e65))
* separate tabular ([973018d](https://github.com/IA-Generative/Muffin/commit/973018de2c635b5787278aaf4fdac3b26c8ffd43))
* tabular query pipeline — planner selection, SQL null handling, markdown answers ([645853e](https://github.com/IA-Generative/Muffin/commit/645853ee0f991066baca42bfe489c44bef52d96b))


### Code Refactoring

* tasks ([4bb65f5](https://github.com/IA-Generative/Muffin/commit/4bb65f51b8ee6b2a04bb9c0418a0d0f9fd002064))

## [0.6.0](https://github.com/IA-Generative/Muffin/compare/v0.5.0...v0.6.0) (2026-09-19)


### Features

* add conversation feedback ([f82da54](https://github.com/IA-Generative/Muffin/commit/f82da547c9bb1becdb690412da0c246f75a73fba))
* add new worker ([6b3cd2d](https://github.com/IA-Generative/Muffin/commit/6b3cd2d02461008ac20e4dc38cb4d526db3c4561))
* connect evaluation to collections ([b1638e6](https://github.com/IA-Generative/Muffin/commit/b1638e6a4e2cfbe81cd5e467e16c5945c5a403c1))
* connection with evaluation ([27c4f5e](https://github.com/IA-Generative/Muffin/commit/27c4f5e7bdce2bcdf6d04fffbc4f080e2d559054))
* differentiate source types visually in sources panel ([dda0b98](https://github.com/IA-Generative/Muffin/commit/dda0b985c46e9bfc22ef8714d9a43ac529075414))
* lazy loading des onglets collection avec routes explicites ([4b728db](https://github.com/IA-Generative/Muffin/commit/4b728dbe80da049238eeee4a4f51f3658ce0a727))
* persist feedback state across page reloads ([221ab03](https://github.com/IA-Generative/Muffin/commit/221ab039a57e98e1691932007b4c14877cba5d77))
* **quality:** filter scores by model and skip already-scored conversations ([1ab097a](https://github.com/IA-Generative/Muffin/commit/1ab097aaf6f986315c29eee136f9d2aed5007273))
* refonte de la page Tâches en tableau dépliable avec pagination ([def054d](https://github.com/IA-Generative/Muffin/commit/def054df9d2efe2af87bddb2a0a78d0ac458afc8))
* restore and edit feedback after page reload ([7ce0896](https://github.com/IA-Generative/Muffin/commit/7ce089672f995563ef99e673b8aeb88c43ad118d))
* stream conversation titles with ChatGPT-style animation ([db15b10](https://github.com/IA-Generative/Muffin/commit/db15b1029eda696e277dc2504de966786b5c9a9b))
* **worker:** add time tool for LLM temporal context ([#56](https://github.com/IA-Generative/Muffin/issues/56)) ([96ea7f6](https://github.com/IA-Generative/Muffin/commit/96ea7f69fc50a241fc76b9be31277c907e68b1be))


### Bug Fixes

* add migration jobs into docker compose ([4253dff](https://github.com/IA-Generative/Muffin/commit/4253dffb96d4823613c2771c57b1637eb131eb47))
* **backend:** delete Meilisearch embeddings when deleting/reindexing a document ([b879c1c](https://github.com/IA-Generative/Muffin/commit/b879c1cd8596138c2f14f82afaec3135bde24b8e))
* **frontend:** show clean error messages instead of technical backend errors ([8d80c9b](https://github.com/IA-Generative/Muffin/commit/8d80c9b6b6ce311a3f0bb210cbd2bd6893f0747d))
* get run after leaving conversation ([7a2c1bc](https://github.com/IA-Generative/Muffin/commit/7a2c1bc7c2f0e9d02c6e99b936386bb6094e6354))
* lint front ([63fa45a](https://github.com/IA-Generative/Muffin/commit/63fa45a7c941d14753028714551a64b5fc0b241d))
* llm interaction bug with collection_id, document_id ([5107cbe](https://github.com/IA-Generative/Muffin/commit/5107cbeb5064bbcf9019effd0710bf9ca385f471))
* re play when it's on error ([fb491fa](https://github.com/IA-Generative/Muffin/commit/fb491fa761900bf0f937cecd93af09b916acfe8c))
* tests and lint ([65ce674](https://github.com/IA-Generative/Muffin/commit/65ce674fc8ca6b790939a4fe870188623a830703))
* visual fix on message ... that go upper now ([6c97ff7](https://github.com/IA-Generative/Muffin/commit/6c97ff799f831efb6c30cb5b65017764f0cb3135))
* web search 500 error and planner short-circuit ([805d043](https://github.com/IA-Generative/Muffin/commit/805d0437103e87b777d327b82bd56a838777c723))

## [0.6.0-rc.4](https://github.com/IA-Generative/Muffin/compare/v0.6.0-rc.3...v0.6.0-rc.4) (2026-09-19)


### Bug Fixes

* tests and lint ([eb592de](https://github.com/IA-Generative/Muffin/commit/eb592de2e09857dc22d8c687d1a8d489cd475399))

## [0.6.0-rc.3](https://github.com/IA-Generative/Muffin/compare/v0.6.0-rc.2...v0.6.0-rc.3) (2026-09-19)


### Features

* add conversation feedback ([2d7dd03](https://github.com/IA-Generative/Muffin/commit/2d7dd030f2c0ed1a9c46a72ae9bd40b38546b9b3))
* connect evaluation to collections ([700cd53](https://github.com/IA-Generative/Muffin/commit/700cd5376ba1abb5379de7e0fb2eeaaf361129f4))
* connection with evaluation ([35c0974](https://github.com/IA-Generative/Muffin/commit/35c097478364d1a522d2163362a32d6558a0b41f))
* **quality:** filter scores by model and skip already-scored conversations ([3100fd6](https://github.com/IA-Generative/Muffin/commit/3100fd69f0fca742fd0a04b3c01d21f568601a5c))

## [0.6.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.6.0-rc.1...v0.6.0-rc.2) (2026-09-19)


### Features

* add new worker ([c2a9add](https://github.com/IA-Generative/Muffin/commit/c2a9add7847f01fce94c2570d1234a4347deb092))

## [0.6.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.6.0-rc...v0.6.0-rc.1) (2026-09-19)


### Features

* **worker:** add time tool for LLM temporal context ([#56](https://github.com/IA-Generative/Muffin/issues/56)) ([4c6b06c](https://github.com/IA-Generative/Muffin/commit/4c6b06c4094f73104eb5ff2f78c0337fa577c6a9))

## [0.6.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.5.0...v0.6.0-rc) (2026-09-19)


### Features

* differentiate source types visually in sources panel ([5e6f671](https://github.com/IA-Generative/Muffin/commit/5e6f6711f1d9ae6465c7945882988418a155800e))
* lazy loading des onglets collection avec routes explicites ([165ad0f](https://github.com/IA-Generative/Muffin/commit/165ad0f851dd588f598f829da31434edadeb042f))
* persist feedback state across page reloads ([005283e](https://github.com/IA-Generative/Muffin/commit/005283e426875a93f33e84b71fb936003d521016))
* refonte de la page Tâches en tableau dépliable avec pagination ([b0263e6](https://github.com/IA-Generative/Muffin/commit/b0263e6f9ba14da3a6c87e5e5c7d18d6f773868d))
* restore and edit feedback after page reload ([c3a1398](https://github.com/IA-Generative/Muffin/commit/c3a13987a0078d84d638d3eb9347ec178c352428))
* stream conversation titles with ChatGPT-style animation ([c804bf1](https://github.com/IA-Generative/Muffin/commit/c804bf1a4dcc134fad9e8d7dfca54259e6e3fe30))


### Bug Fixes

* add migration jobs into docker compose ([ed28d15](https://github.com/IA-Generative/Muffin/commit/ed28d15863985c321212d800f2f447ba6938993c))
* **backend:** delete Meilisearch embeddings when deleting/reindexing a document ([81d426b](https://github.com/IA-Generative/Muffin/commit/81d426b7e4788492964d7f222df7859e90152306))
* **frontend:** show clean error messages instead of technical backend errors ([92f73f8](https://github.com/IA-Generative/Muffin/commit/92f73f8adb09266a5aa17c0daa820e02224c4d19))
* get run after leaving conversation ([009f3c1](https://github.com/IA-Generative/Muffin/commit/009f3c1b3f5257d281c5200aaa567a92b3e1a135))
* lint front ([b7d2680](https://github.com/IA-Generative/Muffin/commit/b7d2680566b7285667a3418c8cbf44cdb3d2f652))
* llm interaction bug with collection_id, document_id ([7ff2776](https://github.com/IA-Generative/Muffin/commit/7ff2776a1516a4eab4ce33930abf7ec21b1e4d0c))
* re play when it's on error ([a555d23](https://github.com/IA-Generative/Muffin/commit/a555d231de334a0f5a6ef29a56191bce22239ef5))
* visual fix on message ... that go upper now ([e6371f2](https://github.com/IA-Generative/Muffin/commit/e6371f2d59fbea66edd311274cc060629833baf8))
* web search 500 error and planner short-circuit ([df0f8d7](https://github.com/IA-Generative/Muffin/commit/df0f8d7cd6a1527af392a2a69e61b9027e1478ac))

## [0.5.0](https://github.com/IA-Generative/Muffin/compare/v0.4.0...v0.5.0) (2026-09-19)


### Features

* **backend:** implement discussion-quality scoring ([#31](https://github.com/IA-Generative/Muffin/issues/31) - backend half) ([6cbf0c9](https://github.com/IA-Generative/Muffin/commit/6cbf0c969a8d27e3f9acd8738a4930eaa4b95b14))
* **backend:** implement retrieval evaluation ([#11](https://github.com/IA-Generative/Muffin/issues/11) - backend half) ([9df2519](https://github.com/IA-Generative/Muffin/commit/9df25191c3887faa2e92d6ed7a58e4e5426157bb))
* **backend:** materialize agent citations as Source rows ([af67622](https://github.com/IA-Generative/Muffin/commit/af67622fc11b12df6b0bd8a234cb6d23f3152690)), closes [#39](https://github.com/IA-Generative/Muffin/issues/39)
* **backend:** persist and aggregate user feedback ([a4887b2](https://github.com/IA-Generative/Muffin/commit/a4887b231428ee638198f3b44b59da080ff43f90)), closes [#30](https://github.com/IA-Generative/Muffin/issues/30)
* evaluate both validated and unvalidated QA pairs, three-way metrics ([33c92e8](https://github.com/IA-Generative/Muffin/commit/33c92e88eb042920a25a7b14164e83016fbc824a))
* **frontend:** add a Qualité dashboard for the 4 quality metric families ([648695e](https://github.com/IA-Generative/Muffin/commit/648695e153cc122ae7f7fe223015aa677d27c32b))
* **frontend:** sample sizes, eval-run picker, cost/latency, discussion length ([163fa5d](https://github.com/IA-Generative/Muffin/commit/163fa5d3b605669b559b7523eaa987f8412db0fd))
* wire source ids into the frontend and feedback into FeedbackSource ([96ef9f4](https://github.com/IA-Generative/Muffin/commit/96ef9f445e30416b58f131933dc1198e8528e935)), closes [#41](https://github.com/IA-Generative/Muffin/issues/41)
* **worker:** add score_discussion, a second task in worker/evaluation ([#31](https://github.com/IA-Generative/Muffin/issues/31)) ([4435090](https://github.com/IA-Generative/Muffin/commit/443509098a9c0d3e7c8695ee66f0a610ef882401))
* **worker:** add worker/evaluation, a dedicated retrieval-evaluation worker ([#11](https://github.com/IA-Generative/Muffin/issues/11)) ([d2ad77c](https://github.com/IA-Generative/Muffin/commit/d2ad77cb6f30a359144fb7f6cbd518d1b9d24798))


### Bug Fixes

* **docker:** add HEALTHCHECK to all service Dockerfiles ([7a3faf5](https://github.com/IA-Generative/Muffin/commit/7a3faf5da71bb18ba6bd64c5e78a89f3a74bf56f))

## [0.5.0-rc.4](https://github.com/IA-Generative/Muffin/compare/v0.5.0-rc.3...v0.5.0-rc.4) (2026-09-19)


### Features

* **backend:** implement discussion-quality scoring ([#31](https://github.com/IA-Generative/Muffin/issues/31) - backend half) ([56d6cd5](https://github.com/IA-Generative/Muffin/commit/56d6cd562204def7b7a9fbaeb308ea80b74b8d67))
* **worker:** add score_discussion, a second task in worker/evaluation ([#31](https://github.com/IA-Generative/Muffin/issues/31)) ([2f38306](https://github.com/IA-Generative/Muffin/commit/2f38306ec1503ee4937985fa8f318e03e5edeafe))

## [0.5.0-rc.3](https://github.com/IA-Generative/Muffin/compare/v0.5.0-rc.2...v0.5.0-rc.3) (2026-09-19)


### Features

* **backend:** implement retrieval evaluation ([#11](https://github.com/IA-Generative/Muffin/issues/11) - backend half) ([8885730](https://github.com/IA-Generative/Muffin/commit/88857304babfbe2dfe4312211cbd6b1ce01f4b10))
* evaluate both validated and unvalidated QA pairs, three-way metrics ([9e202bc](https://github.com/IA-Generative/Muffin/commit/9e202bc6d7e9ee91c861e90417695b916cad6041))
* **worker:** add worker/evaluation, a dedicated retrieval-evaluation worker ([#11](https://github.com/IA-Generative/Muffin/issues/11)) ([c50d810](https://github.com/IA-Generative/Muffin/commit/c50d81027cb9664b6020b954f81a6391c120655d))

## [0.5.0-rc.2](https://github.com/IA-Generative/Muffin/compare/v0.5.0-rc.1...v0.5.0-rc.2) (2026-09-19)


### Features

* **frontend:** add a Qualité dashboard for the 4 quality metric families ([ff94228](https://github.com/IA-Generative/Muffin/commit/ff94228a615c29cfac62ee6187b834ec0f7447d7))
* **frontend:** sample sizes, eval-run picker, cost/latency, discussion length ([5f8fd16](https://github.com/IA-Generative/Muffin/commit/5f8fd16fd0adf905a501455bb774e6113fed1131))

## [0.5.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.5.0-rc...v0.5.0-rc.1) (2026-09-19)


### Features

* **backend:** materialize agent citations as Source rows ([8221da1](https://github.com/IA-Generative/Muffin/commit/8221da12acfd56417a732f78a0c3c09cf9607eee)), closes [#39](https://github.com/IA-Generative/Muffin/issues/39)
* wire source ids into the frontend and feedback into FeedbackSource ([48de759](https://github.com/IA-Generative/Muffin/commit/48de759ab45cc1dd4d670ad068ed262d52410c6c)), closes [#41](https://github.com/IA-Generative/Muffin/issues/41)

## [0.5.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.4.0...v0.5.0-rc) (2026-09-19)


### Features

* **backend:** persist and aggregate user feedback ([88c4b09](https://github.com/IA-Generative/Muffin/commit/88c4b093276e66172b7134040cf2d6997dd59ce5)), closes [#30](https://github.com/IA-Generative/Muffin/issues/30)

## [0.4.0](https://github.com/IA-Generative/Muffin/compare/v0.3.1...v0.4.0) (2026-09-19)


### Features

* **agent:** add web_search tool backed by SearXNG ([863181e](https://github.com/IA-Generative/Muffin/commit/863181e6b0ac14a8ff6d6e7ca15253f209086804))
* **agent:** route group-shared collections into the agent's VDB search ([86fec3f](https://github.com/IA-Generative/Muffin/commit/86fec3f8a8f45a13b00d37cd846765f8bbc71bb7))
* **auth:** declare OpenAPI security schemes for Swagger UI ([0e54123](https://github.com/IA-Generative/Muffin/commit/0e54123e647eed8e862a8d773e60fd21dc991352))
* **backend:** add web_search_enabled flag to runs ([5d4c885](https://github.com/IA-Generative/Muffin/commit/5d4c88566bc8a495f0f0c0adc18be6f7b56c1e06))
* **backend:** persist and expose the agent's groundedness verdict ([a9201e2](https://github.com/IA-Generative/Muffin/commit/a9201e29e310cbb6878802294a4a36da73b81e3d)), closes [#32](https://github.com/IA-Generative/Muffin/issues/32)
* **collections:** private/public visibility and hashed collection sharing ([f8f2a34](https://github.com/IA-Generative/Muffin/commit/f8f2a34f56d4379b859f55fd4ba451692503c57a))
* **frontend:** add a web-search toggle to the composer's Outils menu ([d0ba546](https://github.com/IA-Generative/Muffin/commit/d0ba546cee257f57735f54ff992c5e58d67a02fe))
* **helm:** add searxng as a chart dependency ([277f453](https://github.com/IA-Generative/Muffin/commit/277f45390edc261054559028941169d47a876b37))
* **search:** replace Qdrant with Meilisearch for hybrid search ([625f93f](https://github.com/IA-Generative/Muffin/commit/625f93ff59b95c400cbe14df6792cc9f2d1a4554))


### Bug Fixes

* **helm:** bump chart version to 0.2.3 ([5a7b214](https://github.com/IA-Generative/Muffin/commit/5a7b214a34ecf8401ddb6002210c541cfcc1d440))

## [0.3.1](https://github.com/IA-Generative/Muffin/compare/v0.3.0...v0.3.1) (2026-09-18)


### Bug Fixes

* **helm:** bump chart version to 0.2.1 ([8245eb1](https://github.com/IA-Generative/Muffin/commit/8245eb1bb6cee218882469de6ce8b21aabe070aa))
* **helm:** rename chart from "helm" to "muffin" ([8df0889](https://github.com/IA-Generative/Muffin/commit/8df08892ccb414c1c2688a4ec2c690a1128729cb))

## [0.3.1-rc](https://github.com/IA-Generative/Muffin/compare/v0.3.0...v0.3.1-rc) (2026-09-18)


### Bug Fixes

* **helm:** bump chart version to 0.2.1 ([6842d67](https://github.com/IA-Generative/Muffin/commit/6842d67872ea57a853a5a490337d04b15b66d10e))
* **helm:** rename chart from "helm" to "muffin" ([f4297e1](https://github.com/IA-Generative/Muffin/commit/f4297e1189b4285b5c72023c6735f2cac24a24a8))

## [0.3.0](https://github.com/IA-Generative/Muffin/compare/v0.2.0...v0.3.0) (2026-09-18)


### Features

* **chat:** let users attach collections to search via a "+" composer picker ([f78d8b8](https://github.com/IA-Generative/Muffin/commit/f78d8b8cd07c383573ea6bb71a39df2a3f3ae802))
* **chat:** split sources into document/tool cards, add page+chunk modal ([3e2b76a](https://github.com/IA-Generative/Muffin/commit/3e2b76aaf270f84300e8e7ee086342336e59c6a3))
* **ci:** add helm chart linting and release pipelines ([6a08243](https://github.com/IA-Generative/Muffin/commit/6a08243adbcc71dc2c031873f143dd7de0ffcfca))
* deep-linkable document modal, two-column layout, backend-proxied screenshots ([960ad86](https://github.com/IA-Generative/Muffin/commit/960ad867367178e496b7bf7b62fcadf879828843))
* document detail modal - summary, tags, paginated pages, QA, entities ([35a4cd7](https://github.com/IA-Generative/Muffin/commit/35a4cd708b7ec9dd521a816ab54842510110fda5))
* **frontend:** animated loading dots and French step labels while a run is in progress ([fd1ceef](https://github.com/IA-Generative/Muffin/commit/fd1ceef60a1b87fcec02ad1af721d97985e69a08))
* **frontend:** collapsible sidebar and conversation title tooltip ([360e287](https://github.com/IA-Generative/Muffin/commit/360e287c131ecf8e3feb4b63e1a23200ec548e90))
* **frontend:** paginate the conversation sidebar (infinite scroll) ([cf8ac7e](https://github.com/IA-Generative/Muffin/commit/cf8ac7ee108e01622805cc45eef1e636a2da47fb))
* **frontend:** rename and delete conversations from the sidebar ([0854225](https://github.com/IA-Generative/Muffin/commit/085422577a645a473bb5d96f34212cae36830a07))
* **frontend:** show a run's step-by-step execution detail alongside sources ([cf5794f](https://github.com/IA-Generative/Muffin/commit/cf5794ffb4a6b380bbbca67b8aed210e2b009d93))
* **frontend:** show elapsed time next to the pending-run indicator ([dd81ad6](https://github.com/IA-Generative/Muffin/commit/dd81ad6bad15ee6c5293c8838a682120638ce2eb))
* **frontend:** wire the chat UI to the real research-agent run API ([09173ba](https://github.com/IA-Generative/Muffin/commit/09173badd24f428a72863b9337f89fd7b4b486e5))
* **helm:** add chart dependencies ([44ab153](https://github.com/IA-Generative/Muffin/commit/44ab1536027a1331375325ed1fda6728bd7d1a53))
* **helm:** add helm charts ([a393cd3](https://github.com/IA-Generative/Muffin/commit/a393cd3abdde59541aaf049466ae2a9aeb83d38d))
* **helm:** replace servicename placeholder with actual components ([d9b26c5](https://github.com/IA-Generative/Muffin/commit/d9b26c536f40b530c820337cb68213d58eb134d8))
* **research-agent:** add knowledge-base introspection tools to the graph ([096f30a](https://github.com/IA-Generative/Muffin/commit/096f30a19fe3f007a3eceb7c8fc6cd2f53f399f1))
* **research-agent:** auto-generate the conversation title from the first Q&A ([f6cdbea](https://github.com/IA-Generative/Muffin/commit/f6cdbea88ae733ecee039983230c8c5f5c571345))
* **research-agent:** implement Run/RunEvent persistence and the LangGraph research DAG ([b44609f](https://github.com/IA-Generative/Muffin/commit/b44609f3f1480f2319f0508c4d47078debd1e0ec))
* **research-agent:** let users pin collections to search from the chat composer ([adad5c0](https://github.com/IA-Generative/Muffin/commit/adad5c068a981b5233bcc3fc6ab47d1b395ad395))
* **research-agent:** persist conversation history and restore it in the frontend ([e5fbd68](https://github.com/IA-Generative/Muffin/commit/e5fbd68f9c311958c02d3efb6791b4fea2fe710c))
* **research-agent:** replace full-text chunk search with Qdrant vector search ([231916f](https://github.com/IA-Generative/Muffin/commit/231916f352d724ef1fa8542d9145db4d8003b786))
* **research-agent:** search qa cache, then summaries, then chunks ([9bff92a](https://github.com/IA-Generative/Muffin/commit/9bff92a423c81672753d2bfef54c85556fbdaa4b))
* **research-agent:** wire HITL end-to-end (resume API, frontend, durable checkpointer) ([ccedddc](https://github.com/IA-Generative/Muffin/commit/ccedddcce8b251ac47071d3a7f51372f33fa1dcc))
* scope entities/relations to the document they were extracted from ([1cd81bc](https://github.com/IA-Generative/Muffin/commit/1cd81bcc429f36050b531f86e7a04210402a6748))


### Bug Fixes

* **backend:** resolve a working embedding model for new collections ([ca0d7f5](https://github.com/IA-Generative/Muffin/commit/ca0d7f5d1b19e8c46b83156c88d1251053928d7b))
* **ci:** gitlab kaniko jobs pointed at a different project's Dockerfiles ([e6d52e6](https://github.com/IA-Generative/Muffin/commit/e6d52e62d2d29a365a946122d69928b07c433c85))
* **ci:** prefix gitlab image tags with muffin- ([9fe2d3a](https://github.com/IA-Generative/Muffin/commit/9fe2d3a7ff9c8e17bb431d8d04bca8cb5e08d782))
* **execution-detail:** 422 on GET /runs/{id}/events emptied the panel every time ([da60d46](https://github.com/IA-Generative/Muffin/commit/da60d468e6488516df4960932b5fb6a22a26822c))
* **execution-detail:** timeline groups frozen at mount, never updated ([9b59184](https://github.com/IA-Generative/Muffin/commit/9b5918463171ce4b99e085f1d12353d7689cf47f))
* **frontend:** conversation menu got clipped on the first row and didn't close reliably ([797de83](https://github.com/IA-Generative/Muffin/commit/797de8347d22e208bd479ca513a903ed40c0db91))
* **frontend:** fix TS build errors breaking the frontend Docker build ([61637b7](https://github.com/IA-Generative/Muffin/commit/61637b72a969cebbed62badcb5089cdef51559dc))
* **frontend:** render citation footnotes instead of raw evidence uuids ([91117a5](https://github.com/IA-Generative/Muffin/commit/91117a5818559d6a47e9d3375025ea28a53f811e))
* **frontend:** resolve aliased conversation id before renaming ([7f21e5a](https://github.com/IA-Generative/Muffin/commit/7f21e5a9811e7a36cceb008e0ab8a3ee036fb327))
* **frontend:** sync the URL to the real conversation id after the first run ([ff39c8e](https://github.com/IA-Generative/Muffin/commit/ff39c8ec9d861ad1d2eed9545f70a6a3dda00ce2))
* **research-agent:** resolve follow-up questions against conversation history ([e0b984a](https://github.com/IA-Generative/Muffin/commit/e0b984a5d9ca36e8ccc318d0d90750d261dbdc4c))
* **research-agent:** restore per-node current_activity updates during a run ([08182e9](https://github.com/IA-Generative/Muffin/commit/08182e958b3a0386f069860e1bfa5cbe9b0c2434))
* **research-agent:** restored messages weren't citation-processed, and unmatched ids leaked raw ([1009945](https://github.com/IA-Generative/Muffin/commit/1009945f15a50aa04e09a8bd5e030cb536d8bcb8))
* **research-agent:** three bugs found testing "how many collections do I have" live ([9e1cbe1](https://github.com/IA-Generative/Muffin/commit/9e1cbe14240b2413c3e5cfe1b3b1ca9a397c3ae0))


### Performance Improvements

* **research-agent:** cap conversation history threaded into a new run ([4fe760b](https://github.com/IA-Generative/Muffin/commit/4fe760b6216a003240488653b78b3934888ba657))
* **research-agent:** fetch the chat model once per run instead of once per node ([064ec1e](https://github.com/IA-Generative/Muffin/commit/064ec1e44494dd0a31f2471e3af87fce760045bb))
* **research-agent:** skip the grounding check for simple/meta answers ([91a3427](https://github.com/IA-Generative/Muffin/commit/91a3427a103fffa90e0ee59b17f71d514a2678d3))

## [0.3.0-rc.1](https://github.com/IA-Generative/Muffin/compare/v0.3.0-rc...v0.3.0-rc.1) (2026-09-18)


### Features

* **chat:** let users attach collections to search via a "+" composer picker ([9d8c5d5](https://github.com/IA-Generative/Muffin/commit/9d8c5d59acd0d646d640c2a3fef442df770bf8a5))
* **chat:** split sources into document/tool cards, add page+chunk modal ([0d335c8](https://github.com/IA-Generative/Muffin/commit/0d335c8f8388082d9104aef95abc22f1c623a6e3))
* deep-linkable document modal, two-column layout, backend-proxied screenshots ([99692a7](https://github.com/IA-Generative/Muffin/commit/99692a708f9d2519ac3eee66ccf82610e0814dcd))
* document detail modal - summary, tags, paginated pages, QA, entities ([cbdc0a5](https://github.com/IA-Generative/Muffin/commit/cbdc0a588eda0c3e33633615ea7a975876bb4dee))
* **frontend:** animated loading dots and French step labels while a run is in progress ([9172117](https://github.com/IA-Generative/Muffin/commit/9172117f4f07a0332b0a8050f0323296eec2deea))
* **frontend:** collapsible sidebar and conversation title tooltip ([51203b2](https://github.com/IA-Generative/Muffin/commit/51203b23b71bbe2a40ad2dc6bb7d7b54356b5ba4))
* **frontend:** paginate the conversation sidebar (infinite scroll) ([c8159d1](https://github.com/IA-Generative/Muffin/commit/c8159d195b129e9f6c2b86ad0d573d2d3f912458))
* **frontend:** rename and delete conversations from the sidebar ([58d4626](https://github.com/IA-Generative/Muffin/commit/58d4626a2dade342c80683a81a26fa3d5cbc29ea))
* **frontend:** show a run's step-by-step execution detail alongside sources ([c3f473a](https://github.com/IA-Generative/Muffin/commit/c3f473af45730cf9f88ecd72fbf7eae6d6a53f2e))
* **frontend:** show elapsed time next to the pending-run indicator ([95f7d0d](https://github.com/IA-Generative/Muffin/commit/95f7d0d53228bf6208dd678da87728c3d12b8d83))
* **frontend:** wire the chat UI to the real research-agent run API ([12f2201](https://github.com/IA-Generative/Muffin/commit/12f2201345fa60801b5fb1abf3aa606bb21b7805))
* **research-agent:** add knowledge-base introspection tools to the graph ([33c8088](https://github.com/IA-Generative/Muffin/commit/33c808853d2e53e48319675bd0056321afc52a10))
* **research-agent:** auto-generate the conversation title from the first Q&A ([14b82b0](https://github.com/IA-Generative/Muffin/commit/14b82b0d7240669502296276f4174436ed765888))
* **research-agent:** implement Run/RunEvent persistence and the LangGraph research DAG ([2f277aa](https://github.com/IA-Generative/Muffin/commit/2f277aa2189018ff5c8bec14bff3e9190ad67721))
* **research-agent:** let users pin collections to search from the chat composer ([658628d](https://github.com/IA-Generative/Muffin/commit/658628d1547722d42d683cad3db05eb5f2b55840))
* **research-agent:** persist conversation history and restore it in the frontend ([f25ce53](https://github.com/IA-Generative/Muffin/commit/f25ce530920fab1e331bf1fdb8303ee1b3b60ba9))
* **research-agent:** replace full-text chunk search with Qdrant vector search ([6c86a58](https://github.com/IA-Generative/Muffin/commit/6c86a58d6c2ab954b093f04bbabd3d31fdebdefb))
* **research-agent:** search qa cache, then summaries, then chunks ([5f92a66](https://github.com/IA-Generative/Muffin/commit/5f92a66114be3f0781ba9faac22c4c77b6560ce5))
* **research-agent:** wire HITL end-to-end (resume API, frontend, durable checkpointer) ([c23232a](https://github.com/IA-Generative/Muffin/commit/c23232afb6710e73663adc261e857a2277168556))
* scope entities/relations to the document they were extracted from ([8941227](https://github.com/IA-Generative/Muffin/commit/8941227e47b485e525cd5e1de7bc04cc92126aa1))


### Bug Fixes

* **backend:** resolve a working embedding model for new collections ([fbdeeae](https://github.com/IA-Generative/Muffin/commit/fbdeeae1a18f175856fb3c766f1a486e6dd6eee6))
* **ci:** gitlab kaniko jobs pointed at a different project's Dockerfiles ([168d2eb](https://github.com/IA-Generative/Muffin/commit/168d2ebcbc72dc0a3cd2f599fe785239fa1062a0))
* **ci:** prefix gitlab image tags with muffin- ([c3522eb](https://github.com/IA-Generative/Muffin/commit/c3522eb855e105ed7f76ada0fdde31f6abb50e91))
* **execution-detail:** 422 on GET /runs/{id}/events emptied the panel every time ([c2e8c89](https://github.com/IA-Generative/Muffin/commit/c2e8c8933deef7b648393feea2b600caf1280fe5))
* **execution-detail:** timeline groups frozen at mount, never updated ([2f42f26](https://github.com/IA-Generative/Muffin/commit/2f42f26d07cc10dbb33acf371bd66a9e1dcaa2e7))
* **frontend:** conversation menu got clipped on the first row and didn't close reliably ([4aeb60d](https://github.com/IA-Generative/Muffin/commit/4aeb60d83e6faedf8bf4fe96f78da1a0ce376c01))
* **frontend:** fix TS build errors breaking the frontend Docker build ([e99caf0](https://github.com/IA-Generative/Muffin/commit/e99caf0d9312105949c6d26a0e24265e17583967))
* **frontend:** render citation footnotes instead of raw evidence uuids ([9dfe2c5](https://github.com/IA-Generative/Muffin/commit/9dfe2c5ddae3b49ab9917fb7f5970b5904af7b86))
* **frontend:** resolve aliased conversation id before renaming ([1edf89a](https://github.com/IA-Generative/Muffin/commit/1edf89a569254083742960f6ba7f3db08def9b69))
* **frontend:** sync the URL to the real conversation id after the first run ([81f1aef](https://github.com/IA-Generative/Muffin/commit/81f1aef354f1a27cd9880e9644c5f842e540920c))
* **research-agent:** resolve follow-up questions against conversation history ([7ac9131](https://github.com/IA-Generative/Muffin/commit/7ac9131d7c5e48aa5fc728fa85aeb0eed36cee44))
* **research-agent:** restore per-node current_activity updates during a run ([2ff4a2c](https://github.com/IA-Generative/Muffin/commit/2ff4a2ca42bfbac1b1c5cb5d1f322ac225a55163))
* **research-agent:** restored messages weren't citation-processed, and unmatched ids leaked raw ([e6f8e87](https://github.com/IA-Generative/Muffin/commit/e6f8e8734563235de2818109428951a0a81a641b))
* **research-agent:** three bugs found testing "how many collections do I have" live ([f193cd4](https://github.com/IA-Generative/Muffin/commit/f193cd4ae3ca0192769c1d10a64b5b25717e2c76))


### Performance Improvements

* **research-agent:** cap conversation history threaded into a new run ([8e78387](https://github.com/IA-Generative/Muffin/commit/8e7838736cf7449e15252c8da5ed82767e7704b7))
* **research-agent:** fetch the chat model once per run instead of once per node ([78ce5c5](https://github.com/IA-Generative/Muffin/commit/78ce5c553f6c3269d626e227c2a216f5f9367c94))
* **research-agent:** skip the grounding check for simple/meta answers ([8083fc7](https://github.com/IA-Generative/Muffin/commit/8083fc76524a55a547b36b1b3695fad1fda463ca))

## [0.3.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.2.0...v0.3.0-rc) (2026-09-17)


### Features

* **ci:** add helm chart linting and release pipelines ([57bb5c9](https://github.com/IA-Generative/Muffin/commit/57bb5c9ce5f05e857c675e926aac5907baae9b96))
* **helm:** add chart dependencies ([28a4059](https://github.com/IA-Generative/Muffin/commit/28a4059d6cf2c5b7033dec04c6b6dba241e07254))
* **helm:** add helm charts ([2eb8bca](https://github.com/IA-Generative/Muffin/commit/2eb8bca0b8735f6d19e038e03a0f63c3d2071eb2))
* **helm:** replace servicename placeholder with actual components ([9de47ed](https://github.com/IA-Generative/Muffin/commit/9de47edb25a05454da6e5a83367f0e4f0494bb5b))

## [0.2.0](https://github.com/IA-Generative/Muffin/compare/v0.1.0...v0.2.0) (2026-09-17)


### Features

* add backend service with Redis and Keycloak integration ([951cd40](https://github.com/IA-Generative/Muffin/commit/951cd402da360090d014669ba1d910ad8a4d8b41))
* add chat functionality with message handling and sources display ([7f8b6bf](https://github.com/IA-Generative/Muffin/commit/7f8b6bf1ae732fe5cee28fea768cad805915c70e))
* add qa into front ([0ae35f8](https://github.com/IA-Generative/Muffin/commit/0ae35f88858e20c809525c3ae2e7d4637730b8c4))
* admini collections ([478ac2f](https://github.com/IA-Generative/Muffin/commit/478ac2ff9a301dc8f689a7203c7f766f63e15180))
* **backend:** add collections CRUD, repository/service layers, and generic pagination ([b24684c](https://github.com/IA-Generative/Muffin/commit/b24684cc1b8cef04670b75163febbc530e180009))
* **backend:** add kecloak integration ([1c200bf](https://github.com/IA-Generative/Muffin/commit/1c200bf8f56edcd79eb6d9355822195997454827))
* **backend:** add worker-facing internal API (API key auth) for document ingestion ([55a9564](https://github.com/IA-Generative/Muffin/commit/55a9564fb83e4a57fa3d5474b5eeac190f842f57))
* **bakend:** add models choice ([1d96b93](https://github.com/IA-Generative/Muffin/commit/1d96b9379fdc0b0aad6d9a565231f772d3438e6a))
* **ci:** add initial configuration files for release management and CI/CD ([d2e4908](https://github.com/IA-Generative/Muffin/commit/d2e4908e65d56b9ba84f0c21a51f359391004d42))
* **collections:** persist chunking/embedding/instructions settings, add per-step model pickers ([d03f364](https://github.com/IA-Generative/Muffin/commit/d03f3648dfcf7705bd0457fc390b8855feba37ee))
* **collections:** sliding-window params per pipeline step, new Résumé section, modern card layout ([32ee12f](https://github.com/IA-Generative/Muffin/commit/32ee12fdae6de3efd5a256a2aafe67221bf931e6))
* **documents:** real upload/delete/reindex wired end-to-end, plus type-to-confirm delete ([0b6d6af](https://github.com/IA-Generative/Muffin/commit/0b6d6af321163859487638b00dc8afacb9bba7a0))
* enhance collections management with detailed views, pagination, and search functionality ([c4a7b7b](https://github.com/IA-Generative/Muffin/commit/c4a7b7b0310e40b8a36acaca6a8abd144c28142e))
* **frontend:** add vue-router for conversation and collection URLs ([6bd5e83](https://github.com/IA-Generative/Muffin/commit/6bd5e834176b6139dbf666615cf623edfd87983b))
* **frontend:** connect collections to the backend, embedding-model picker, settings tab first ([9f7b10e](https://github.com/IA-Generative/Muffin/commit/9f7b10e0bd0013c29bc93997e39288685d6aab31))
* **frontend:** require a name and confirmed settings before using a collection ([f4d8e39](https://github.com/IA-Generative/Muffin/commit/f4d8e390c42342ae5df8813c5d368c3b6a857b00))
* task integration ([e3249b7](https://github.com/IA-Generative/Muffin/commit/e3249b7066409cb9d975986c8768d9349f7f215a))
* **worker:** add document_process Celery worker (liteparse + scrapling + RustFS) ([b5dceb4](https://github.com/IA-Generative/Muffin/commit/b5dceb4dbe83f2101f1426846154bce9392399c1))


### Bug Fixes

* **ci:** specify pnpm version via frontend/package.json for lint-frontend ([49b8dfc](https://github.com/IA-Generative/Muffin/commit/49b8dfcffa973b80fcebf415c6bf0f65aa669aba))
* **docker:** backend had no RUSTFS_* env vars, so uploads failed silently ([195eaa2](https://github.com/IA-Generative/Muffin/commit/195eaa25dd7ba92cebb4fa8cbd0390ffe4765b18))
* **docker:** make backend FRONTEND_URL overridable via .env ([b0d5960](https://github.com/IA-Generative/Muffin/commit/b0d5960f31ec84f7a5de067f80d39f14458d8bdf))
* **frontend:** stop the file picker from reopening after choosing a file ([2b401b7](https://github.com/IA-Generative/Muffin/commit/2b401b76aeb6c7ea14849aa75ff619889c621aa5))
* **release:** bump backend version with the release manifest ([abdf53c](https://github.com/IA-Generative/Muffin/commit/abdf53c12250f4c205165937b8ce03111dd0bd3c))
* **release:** bump frontend version alongside the release manifest ([6353338](https://github.com/IA-Generative/Muffin/commit/63533380989efc836dad8625e4ac4921354c04fd))

## [0.2.0-rc](https://github.com/IA-Generative/Muffin/compare/v0.1.0...v0.2.0-rc) (2026-09-17)


### Features

* add backend service with Redis and Keycloak integration ([2dac2be](https://github.com/IA-Generative/Muffin/commit/2dac2beee78e80e512eca13d9a3bea20226c1cf2))
* add chat functionality with message handling and sources display ([55e772a](https://github.com/IA-Generative/Muffin/commit/55e772a25b1e773263d8c7955413cee531010f5d))
* add qa into front ([792e8e4](https://github.com/IA-Generative/Muffin/commit/792e8e47e6b868a04d8468ef210db2e4329e6a81))
* admini collections ([ad8d9f6](https://github.com/IA-Generative/Muffin/commit/ad8d9f607615231a2b820d75c529b414be1cade6))
* backend connection ([25ad92a](https://github.com/IA-Generative/Muffin/commit/25ad92af0f98f9498d1bde52b7589e7dd711ad0c))
* **backend:** add collections CRUD, repository/service layers, and generic pagination ([fb38db2](https://github.com/IA-Generative/Muffin/commit/fb38db2611aebe8ce7c35ded693bb003de90f7a2))
* **backend:** add kecloak integration ([e2ae294](https://github.com/IA-Generative/Muffin/commit/e2ae294893bc1c173e536175b127911bd0af3c60))
* **backend:** add worker-facing internal API (API key auth) for document ingestion ([7354c91](https://github.com/IA-Generative/Muffin/commit/7354c91371d417a2933f7d5c190ee8652df811ee))
* **bakend:** add models choice ([87c0129](https://github.com/IA-Generative/Muffin/commit/87c01294768b4b013b5d23b5d58364541bc3a064))
* **ci:** add initial configuration files for release management and CI/CD ([f577e10](https://github.com/IA-Generative/Muffin/commit/f577e1015f5c11ce9c338ab1b39e65cb6b352c7a))
* **collections:** persist chunking/embedding/instructions settings, add per-step model pickers ([6844705](https://github.com/IA-Generative/Muffin/commit/684470527226b5d933ee8c3c60874bda4e8496f4))
* **collections:** sliding-window params per pipeline step, new Résumé section, modern card layout ([f75c904](https://github.com/IA-Generative/Muffin/commit/f75c904c8a8c43cbfcd9bba1a9d1851b8647b70b))
* **documents:** real upload/delete/reindex wired end-to-end, plus type-to-confirm delete ([f247892](https://github.com/IA-Generative/Muffin/commit/f2478927b7434a6679dd666ee4836682bf898e87))
* enhance collections management with detailed views, pagination, and search functionality ([342cddd](https://github.com/IA-Generative/Muffin/commit/342cdddcca872c582da3a81595836437e34d5019))
* **frontend:** add vue-router for conversation and collection URLs ([3f0daeb](https://github.com/IA-Generative/Muffin/commit/3f0daeb62929ee26f6fbac1e474605d354cd0f2c))
* **frontend:** connect collections to the backend, embedding-model picker, settings tab first ([de82dff](https://github.com/IA-Generative/Muffin/commit/de82dfff300fdae79f17887bf498992395525bb5))
* **frontend:** require a name and confirmed settings before using a collection ([a9c2776](https://github.com/IA-Generative/Muffin/commit/a9c2776723a4a2df47a3b6f41369f388529a1b3b))
* task integration ([5209fc7](https://github.com/IA-Generative/Muffin/commit/5209fc7d65e50c530109b96f4dfcda6ef806b6b9))
* **worker:** add document_process Celery worker (liteparse + scrapling + RustFS) ([84ee957](https://github.com/IA-Generative/Muffin/commit/84ee957947d439ba7161246f99ea899427ba2d78))


### Bug Fixes

* **ci:** specify pnpm version via frontend/package.json for lint-frontend ([aa3a2e4](https://github.com/IA-Generative/Muffin/commit/aa3a2e47b26ecdd28879a9d838e1072a7dcfc0ee))
* **docker:** backend had no RUSTFS_* env vars, so uploads failed silently ([78fe758](https://github.com/IA-Generative/Muffin/commit/78fe7586c94d5241d199be85610e95b403d8d958))
* **docker:** make backend FRONTEND_URL overridable via .env ([a851e86](https://github.com/IA-Generative/Muffin/commit/a851e86215821e6dcd990a9dacac8306a9b8ea6d))
* **frontend:** stop the file picker from reopening after choosing a file ([5e83852](https://github.com/IA-Generative/Muffin/commit/5e838522cccda086f066cbfca5bf041a0b2692d7))
* **release:** bump backend version with the release manifest ([6c1f537](https://github.com/IA-Generative/Muffin/commit/6c1f537ad677f66e10959dc559a92665de5dc3d1))
* **release:** bump frontend version alongside the release manifest ([ac809c7](https://github.com/IA-Generative/Muffin/commit/ac809c7ff87c76fcce2ffddfad455841a65dd45b))
