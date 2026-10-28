---
type: auteur
tags: [tarski, vérité, logique, sémantique]
---

# Alfred Tarski (1901-1983)

Alfred Tarski, né Alfred Teitelbaum le 14 janvier 1901 à Varsovie et mort le 26 octobre 1983 à Berkeley, est le logicien qui a donné à la notion de vérité son statut de concept technique rigoureux. Son œuvre ne relève pas de la métaphysique de la vérité mais de la **sémantique formelle** : il ne demande pas « qu'est-ce que la vérité ? » au sens où le faisait la tradition, il demande **comment définir correctement le prédicat « vrai » pour un langage donné**, sans produire de contradiction. Cette reformulation a eu des effets philosophiques considérables, bien au-delà de la logique.

## 1. Situation

**Un mathématicien dans la Pologne de l'entre-deux-guerres.** Tarski appartient à la grande génération de l'**école de Lvov-Varsovie**, issue du magistère de Kazimierz Twardowski. Il étudie à l'université de Varsovie les mathématiques, la philosophie et la biologie ; il soutient en 1924 une thèse de doctorat dirigée par Stanisław Leśniewski, et travaille aux côtés de Łukasiewicz, Kotarbiński, Ajdukiewicz et Sierpiński. Ce milieu est celui d'une logique polonaise de niveau international, qui pratique la formalisation, l'axiomatique et l'analyse du langage scientifique. Tarski en hérite une exigence : **ne pas parler de la vérité en deçà du travail formel**.

**Le contexte intellectuel.** Deux problèmes dominent l'époque. D'une part, la tradition de la vérité-correspondance, héritée d'Aristote et de Thomas d'Aquin, reste philosophiquement vague : on parle d'« adéquation de la pensée et de la chose » sans dire ce que cette relation est ni comment elle fonctionne. D'autre part, la logique mathématique, avec Frege, Russell, Hilbert et bientôt Gödel, a appris à distinguer soigneusement langage et métalangage, syntaxe et sémantique. Tarski veut traiter « vrai » comme un concept qu'on peut **définir explicitement**, au même titre que « nombre premier » ou « conséquence logique ».

**L'émigration.** Invité en 1939 à Harvard pour un congrès sur l'unité de la science, Tarski se trouve aux États-Unis au moment de l'invasion de la Pologne ; il y reste. Il enseigne à l'université de Californie à Berkeley à partir de 1942 et y forme plusieurs générations de logiciens (Solomon Feferman, Richard Montague, Julia Robinson). Il meurt à Berkeley en 1983. Son œuvre majeure, publiée en polonais en 1933, avait été traduite en allemand en 1936 ; sa traduction anglaise paraît en 1956 dans *Logic, Semantics, Metamathematics*. L'article de 1944, *The Semantic Conception of Truth*, en donne une version accessible et deviendra la porte d'entrée philosophique.

**Niveau de discours.** Il faut distinguer constamment, dans la lecture de Tarski : (a) ce qu'il **démontre** techniquement ; (b) ce qu'il **revendique** philosophiquement (notamment sa fidélité à la conception classique de la vérité) ; (c) ce que d'autres (déflationnistes, Davidson, Dummett, Popper) ont **fait** de son résultat. Tarski est un logicien qui se méfie des grandes thèses métaphysiques ; son texte est traversé d'un refus de trancher les questions philosophiques par des moyens non formels.

## 2. Le problème : définir la vérité sans tomber dans le menteur

**Formulation.** Un langage contient des phrases ; certaines sont vraies, d'autres fausses. Peut-on définir le prédicat « est vrai » à l'intérieur de ce langage ? La difficulté est le **paradoxe du menteur** : soit la phrase « cette phrase est fausse ». Si elle est vraie, alors elle est fausse ; si elle est fausse, alors elle est vraie. Le paradoxe n'est pas un jeu verbal : il montre qu'un langage qui peut nommer ses propres phrases, dire qu'elles sont vraies ou fausses, et appliquer la logique classique, engendre une contradiction.

**Diagnostic de Tarski.** Le paradoxe ne vient pas de la notion de vérité en elle-même, mais de la structure du langage ordinaire. Tarski le caractérise comme **« sémantiquement clos »** : il contient (1) ses propres expressions, (2) les noms de ces expressions, (3) les termes sémantiques (« vrai », « désigne », « satisfait »). Un tel langage est aussi **universel** : il prétend pouvoir parler de tout, y compris de lui-même. C'est cette clôture qui rend le menteur formulable.

**Solution.** Distinguer le **langage objet** (celui dont on parle) et le **métalangage** (celui dans lequel on parle du langage objet). Le prédicat « vrai dans L » appartient au métalangage M, qui doit être **essentiellement plus riche** que L : il contient L, les noms des expressions de L, et le vocabulaire sémantique. On obtient une hiérarchie : L₀, L₁, L₂… où chaque niveau ne peut parler de la vérité que du niveau inférieur. La phrase du menteur ne peut plus être construite, parce que « vrai » au niveau n ne s'applique qu'aux phrases du niveau n−1.

**Conséquence.** La vérité n'est pas un prédicat absolu, mais un prédicat **relatif à un langage** : on ne dit pas « p est vrai » tout court, on dit « p est vrai dans L ». Tarski ne nie pas qu'il y ait un usage ordinaire absolu du mot ; il soutient que cet usage, pour être rigoureux, doit être reconstruit comme relatif. C'est une thèse méthodologique forte : **la vérité est une propriété de phrases, non de propositions intemporelles ni d'actes de pensée**.

## 3. La Convention T

**Formulation.** Une définition de « vrai dans L » est **matériellement adéquate** si elle implique, pour **chaque phrase** de L, une équivalence de la forme :

> (T) « s » est vrai dans L si et seulement si p,

où « s » est un **nom** de la phrase (nom structural-descriptif, qui la décrit par sa composition), et p est la **traduction** de cette phrase dans le métalangage. Tarski appelle « Convention T » l'exigence que toutes ces équivalences soient conséquence de la définition.

**L'exemple canonique.** « La neige est blanche » est vraie si et seulement si la neige est blanche. Ce n'est pas une découverte empirique : c'est la forme que doit prendre toute équivalence correcte. Le membre de droite ne parle pas de la phrase, il parle du monde ; le membre de gauche parle de la phrase. La Convention T articule ainsi **usage et mention** : entre guillemets, la phrase est mentionnée ; sans guillemets, elle est utilisée.

**Ce que la Convention T n'est pas.** Elle n'est pas une définition de la vérité, mais un **critère d'adéquation matérielle**. Elle ne dit pas ce qui rend une phrase vraie ; elle fixe le test que toute définition doit passer. Une définition purement formelle pourrait satisfaire la Convention T sans être philosophiquement éclairante — d'où la nécessité d'une construction effective.

**Portée.** La Convention T capte l'intuition aristotélicienne : « dire de ce qui est que cela est, et de ce qui n'est pas que cela n'est pas, c'est le vrai » (*Métaphysique*, Γ, 7, 1011b25-27). Tarski cite explicitement ce passage en 1944 pour situer sa définition dans la tradition de la **vérité-correspondance**. Mais il le fait avec une prudence remarquable : il ne prétend pas que sa définition « explique » la correspondance ; il prétend qu'elle en donne la forme correcte pour les langages formalisés.

**Objection immédiate.** La Convention T présuppose la notion de **traduction** : pour énoncer l'équivalence, il faut savoir ce que la phrase veut dire dans le métalangage. N'est-ce pas circulaire ? Tarski répond que la traduction n'est pas une définition de la vérité, mais une condition de son explicitation : on ne peut pas définir la vérité d'un langage qu'on ne comprend pas déjà. La circularité est évitée parce que la traduction est une relation entre deux langages, non une définition du vrai.

## 4. La construction technique : satisfaction et récursion

**Le problème.** Il ne suffit pas de dire « vrai si et seulement si » ; il faut construire une définition **explicite**, non circulaire, qui ne contienne pas le mot « vrai ». Comment faire, alors que la vérité dépend de la structure des phrases (négation, conjonction, quantification) ?

**La solution : la satisfaction.** Tarski définit d'abord une notion plus générale : la **satisfaction** d'une formule ouverte par une suite infinie d'objets du domaine. « x est blanc » est satisfait par les suites dont le premier terme est blanc. La définition est **récursive** : on la donne pour les formules atomiques, puis on l'étend aux formules complexes (négation, conjonction, quantification) en fonction de la composition syntaxique. La récursion porte sur la **complexité des formules**, non sur la vérité elle-même ; elle est donc bien fondée.

**La vérité comme cas limite.** Une phrase est **close** (sans variable libre). Elle est vraie si elle est satisfaite par **toute** suite d'objets ; elle est fausse si elle n'est satisfaite par aucune. La vérité se définit ainsi à partir de la satisfaction, et la satisfaction à partir de la dénotation des termes et de l'application des prédicats. Le mot « vrai » n'apparaît nulle part dans les clauses de la définition : il n'apparaît qu'au terme de la construction, comme le nom de la propriété définie.

**Ce que cela montre.** La vérité n'est pas une relation mystérieuse entre une phrase et un « fait » ; elle est une propriété **structurale** : être satisfaite par toutes les suites. La correspondance est analysée en termes de **dénotation** et de **satisfaction**, c'est-à-dire en termes de relations entre expressions et objets. C'est en ce sens que la conception de Tarski est dite **sémantique** : elle utilise la référence, non la psychologie du jugement.

**Conséquence technique.** La définition de Tarski fonde la **théorie des modèles** : un modèle est une structure qui satisfait un ensemble de phrases ; la vérité dans un modèle est la notion centrale. Elle fonde aussi la sémantique formelle des langages de programmation et la théorie de la vérité en logique mathématique.

## 5. Le théorème d'indéfinissabilité

**Énoncé.** Pour tout système formel cohérent S suffisamment riche pour exprimer l'arithmétique élémentaire (et dont la syntaxe est arithmétisable), l'ensemble des codes des phrases vraies de S **n'est pas définissable dans S**. Autrement dit : on ne peut pas construire, dans le langage de S, un prédicat « Vrai(x) » qui s'applique exactement aux phrases vraies de S.

**L'idée de la preuve.** Elle repose sur la **diagonalisation**, comme le théorème de Gödel. Supposons qu'un prédicat Vrai(x) soit définissable dans S. On construit alors, par un procédé diagonal, une phrase G qui dit d'elle-même : « je ne suis pas vraie ». Si G est vraie, elle dit vrai, donc elle n'est pas vraie ; si elle n'est pas vraie, elle dit vrai, donc elle est vraie. Contradiction. Donc aucun tel prédicat n'existe.

**Conséquence.** La vérité d'un langage ne peut être définie que dans un **métalangage** plus riche. La hiérarchie de Tarski n'est pas une commodité pédagogique : elle est une **nécessité logique**. Un langage qui voudrait dire sa propre vérité, en contenant son propre prédicat de vérité et en conservant la logique classique, est contradictoire.

**Lien avec Gödel.** Tarski établit ce résultat au début des années 1930, en parallèle des travaux de Gödel (1931). Le théorème d'indéfinissabilité permet de démontrer l'**incomplétude** de l'arithmétique : si l'ensemble des vérités était définissable, il serait axiomatisable, et l'on pourrait décider toute phrase ; or il ne l'est pas. Tarski en tire une conséquence philosophique : **la vérité déborde toujours le langage qui la porte**.

**Objection.** Le théorème ne concerne que les langages formalisés ; la langue naturelle n'est pas un système formel. Tarski le reconnaît volontiers : il ne prétend pas que la vérité de la langue ordinaire soit « impossible », il soutient que la notion ordinaire est confuse et que la reconstruction formelle est le seul moyen d'en faire un concept rigoureux. La portée du théorème est donc **conditionnelle** : elle vaut pour tout langage suffisamment expressif et soumis à la logique classique.

## 6. Portée philosophique : correspondance, déflation, réalisme

### 6.1 Tarski est-il un théoricien de la correspondance ?

**Ce que dit Tarski.** Il se réclame de la conception classique : la vérité est l'accord de la phrase avec la réalité. Mais sa définition ne postule aucune entité intermédiaire (fait, proposition, représentation) : elle relie des phrases à des objets par la dénotation et la satisfaction. C'est une **correspondance désenchantée**, sans mythologie du « fait ».

**La lecture déflationniste.** Pour Ramsey (1927), Quine ou Horwich (1990), la Convention T montre que le prédicat « vrai » est **transparent** : dire « p est vrai » revient à dire p. Le prédicat de vérité ne sert qu'à **généraliser** (« tout ce qu'a dit X est vrai ») sans répéter les phrases une à une. Les déflationnistes retiennent donc le schéma T, mais refusent l'idée d'une propriété substantielle de vérité. Tarski lui-même n'était pas déflationniste : il croyait définir une propriété réelle. Il faut donc distinguer **l'usage déflationniste de Tarski** de **la doctrine de Tarski**.

**Objection à la lecture déflationniste.** La définition de Tarski n'est pas ontologiquement neutre : elle présuppose un domaine d'objets, une relation de dénotation, une syntaxe. Elle ne dit pas seulement « p est vrai iff p » ; elle construit la vérité à partir de la satisfaction. C'est pourquoi certains philosophes (Field, 1972) reprochent à Tarski de ne pas avoir réduit la vérité à des notions non sémantiques : la satisfaction reste primitive.

### 6.2 Davidson : la vérité comme théorie du sens

Donald Davidson reprend la forme tarskienne pour en faire une **théorie du sens** pour les langues naturelles (« Truth and Meaning », 1967). L'idée : connaître le sens d'une phrase, c'est connaître ses **conditions de vérité** ; une théorie de la vérité à la Tarski, compositionnelle, fournit donc une théorie du sens. La Convention T devient le cadre d'une **interprétation radicale** : le linguiste construit la théorie qui rend le comportement verbal des locuteurs intelligible.

**Difficulté.** La Convention T exige un métalangage plus riche et une traduction ; pour une langue naturelle, on ne dispose pas d'un métalangage neutre. Davidson déplace la difficulté : la théorie de la vérité n'est pas une définition préalable, mais une **hypothèse empirique** sur ce que les locuteurs veulent dire. Plus tard (« The Folly of Trying to Define Truth », 1996), il renonce à définir la vérité et la tient pour un concept primitif — tout en continuant à en faire le centre de la théorie du sens.

### 6.3 Dummett et la critique de la définition « modeste »

Michael Dummett objecte que la définition tarskienne est **modeste** (*modest*) : elle dit quelles phrases sont vraies, mais elle n'explique pas comment un locuteur peut **manifester** la maîtrise de ces conditions. Une théorie du sens doit être liée à l'**usage**, à la capacité de reconnaître une vérification. La vérité tarskienne serait donc une notion trop pauvre pour rendre compte de la compréhension linguistique. Dummett en tire une orientation **vérificationniste** : le sens est déterminé par les conditions de vérification, non par les conditions de vérité. C'est l'une des grandes lignes de clivage de la philosophie analytique après 1970 (réalisme / anti-réalisme).

### 6.4 Popper et la vérité comme idée régulatrice

Karl Popper voit dans Tarski la réponse technique au relativisme et au pragmatisme : la vérité est **objective**, indépendante de ce que la communauté scientifique croit ; elle est la correspondance avec les faits. Popper utilise la définition tarskienne pour penser la **vérisimilitude** : une théorie peut être plus ou moins proche de la vérité sans être vraie. La vérité n'est jamais possédée, mais elle est l'**horizon régulateur** de la recherche. Cette lecture est fidèle à l'esprit de Tarski (la vérité n'est pas épistémique), mais elle en tire une métaphysique réaliste que Tarski lui-même n'énonce pas explicitement.

### 6.5 Réalisme et anti-réalisme

La définition de Tarski est **métaphysiquement neutre** en un sens précis : elle ne dit pas si le domaine d'objets est indépendant de l'esprit, ni si la vérité est accessible. Elle est compatible avec un réalisme (Popper), avec un anti-réalisme sémantique (Dummett, s'il reconstruit la vérité en termes de vérification), et avec des positions minimalistes. C'est pourquoi elle a pu être invoquée par des camps opposés : signe de sa force technique, mais aussi de son **silence philosophique** sur la nature de la vérité.

## 7. Objections et limites

- **La langue naturelle est exclue.** Tarski le reconnaît : sa définition vaut pour des langages formalisés, dont la syntaxe est explicite. Objection : la philosophie de la vérité concerne d'abord la langue ordinaire. Réponse : la reconstruction formelle est un **modèle** ; elle éclaire les fragments formalisables et montre pourquoi la langue ordinaire est paradoxale.
- **La définition ne fournit aucun critère.** Elle ne dit pas comment reconnaître une phrase vraie. Objection : c'est une définition vide. Réponse : c'est précisément le point — la vérité est une notion **sémantique**, non épistémique ; confondre définition et critère, c'est confondre « qu'est-ce que la vérité ? » et « comment la connaître ? ».
- **La critique de Field (1972).** La définition ne réduit pas la vérité à des notions physiques ou naturalistes ; la satisfaction reste un primitif. Elle ne rend pas compte du rôle **explicatif** de la vérité (pourquoi la vérité importe dans l'action et la science).
- **La critique d'Etchemendy (1990).** Étendue à la conséquence logique : la définition tarskienne de la conséquence (vérité dans tous les modèles) ne serait pas une analyse fidèle de l'intuition logique ; elle confondrait vérité **dans un modèle** et vérité **logique**. Débat toujours ouvert.
- **Kripke (1975).** On peut construire des langages qui contiennent leur propre prédicat de vérité, à condition d'abandonner la bivalence et d'admettre des **trous de vérité** ; la hiérarchie de Tarski n'est donc pas la seule solution. La théorie de Kripke (point fixe) est une alternative technique majeure, mais elle modifie la logique.
- **Austin et Strawson (1950).** La vérité n'est peut-être pas une propriété de **phrases**, mais d'**assertions** ou d'actes de parole ; « vrai » sert à approuver, à confirmer, à endosser, non à décrire une propriété. Tarski travaille sur des phrases en langue, pas sur des énonciations situées. Voir [[Auteurs/Austin|Austin]].
- **La traduction.** La Convention T présuppose la compréhension du métalangage ; elle ne fonde pas la vérité, elle la présuppose. Objection herméneutique : la sémantique formelle ne peut pas rendre compte de la **compréhension** d'une langue historique.

## 8. Œuvres et postérité

**Œuvres principales.** *O pojęciu prawdy w językach nauk dedukcyjnych* (Varsovie, 1933 ; trad. all. *Der Wahrheitsbegriff in den formalisierten Sprachen*, *Studia Philosophica*, 1936 ; trad. angl. dans *Logic, Semantics, Metamathematics*, 1956) · « The Semantic Conception of Truth and the Foundations of Semantics », *Philosophy and Phenomenological Research*, 4, 1944, p. 341-376 · « On the Concept of Logical Consequence » (1936) · « The Establishment of Scientific Semantics » (1936) · *A Decision Method for Elementary Algebra and Geometry* (1948) · « Truth and Proof », *Scientific American*, 1969 · avec Stefan Banach, « Sur la décomposition des ensembles de points en parties respectivement congruentes », *Fundamenta Mathematicae*, 1924 (paradoxe de Banach-Tarski).

**Postérité.** La définition tarskienne est devenue le **langage commun** de la sémantique formelle : théorie des modèles, logique algébrique, sémantique des langages de programmation, théorie de la vérité. En philosophie, elle est le point de départ obligé de toute discussion contemporaine de la vérité : déflationnisme (Horwich), théories de la vérité comme correspondance (Field, Kitcher ?), théories épistémiques (Dummett), théories de la vérité partielle (Kripke, Gupta-Belnap), théories déflationnistes de la vérité (Halbach). Davidson en a fait le cœur de la théorie du sens ; Popper, le rempart du réalisme scientifique ; Habermas, en revanche, a opposé à cette conception une théorie **consensuelle** de la vérité, ce qui permet de mesurer l'enjeu : la vérité est-elle une propriété du langage et du monde, ou une propriété de la communication ?

**Réception française.** La notion a pénétré la philosophie française par la logique et la philosophie des sciences (Jean-Toussaint Desanti ? ⚠️), plus que par la métaphysique. ⚠️ À vérifier pour toute attribution précise.

## 9. Réseau

- **Notions** : [[Notions/Vérité|Vérité]] (fiche maîtresse), [[Notions/Langage|Langage]], [[Notions/Science|Science]], [[Notions/Raison|Raison]].
- **Concepts** : [[Concepts/Alètheia|Alètheia]] (la vérité comme dévoilement, contraste heideggérien avec la vérité comme propriété sémantique), [[Concepts/Signe|Signe]] (la dénotation et la satisfaction comme relations sémiotiques).
- **Repères** : [[Repères/Croire - Savoir|Croire / Savoir]], [[Repères/Objectif - Subjectif|Objectif / Subjectif]], [[Repères/Théorie - Pratique|Théorie / Pratique]].
- **Auteurs** : [[Auteurs/Aristote|Aristote]] (la formule de la correspondance, *Métaphysique* Γ), [[Auteurs/Popper|Popper]] (vérité régulatrice et vérisimilitude), [[Auteurs/Austin|Austin]] (la vérité comme acte d'assertion), [[Auteurs/Wittgenstein|Wittgenstein]] (le *Tractatus* et les limites du langage), [[Auteurs/Heidegger|Heidegger]] (l'*alètheia* contre la vérité-proposition), [[Auteurs/Habermas|Habermas]] (vérité consensuelle).
- **Œuvres à créer** : *Le Concept de vérité dans les langages formalisés* (1933) ; *La Conception sémantique de la vérité* (1944).
