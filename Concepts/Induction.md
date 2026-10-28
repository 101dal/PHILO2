---
type: concept
tags: [hume, induction, épistémologie, logique]
---

# Induction

## Définition précise

L'**induction** (du latin *inductio*, « action de conduire vers ») est une inférence qui va du **particulier au général**, ou plus largement du **connu à l'inconnu**, en étendant à des cas non observés ce qui a été constaté dans des cas observés. Elle est **ampliante** (*ampliative*) : sa conclusion dit **plus** que ses prémisses, elle ajoute de l'information. C'est pourquoi elle est **risquée** : les prémisses peuvent être vraies et la conclusion fausse. « Le soleil s'est levé chaque jour jusqu'ici, donc il se lèvera demain » est une induction ; elle n'est pas contenue dans les prémisses.

On distingue traditionnellement :
- l'**induction énumérative** : de *n* cas *A* observés qui sont *B*, on conclut que tous les *A* sont *B* (ou que le prochain le sera) ;
- l'**induction par élimination** : on élimine des hypothèses concurrentes jusqu'à ne garder que la meilleure ;
- l'**induction analogique** : de ressemblances connues on infère des ressemblances inconnues ;
- l'**induction statistique** : d'un échantillon on infère une propriété de la population.

Attention : l'**induction mathématique** (récurrence) n'est **pas** une induction au sens empirique. C'est une **démonstration déductive** : si *P*(0) et si *P*(*n*) implique *P*(*n*+1), alors *P* vaut pour tout *n*. Le mot est trompeur ; elle ne généralise pas à partir de l'expérience, elle démontre une propriété d'une structure.

## Chez quel(s) auteur(s) : contexte et arguments

### Hume : le problème de l'induction

C'est David Hume qui donne au problème sa forme définitive, dans le *Traité de la nature humaine* (1739-1740, livre I, partie III, section 6 : « De l'inférence de l'impression à l'idée ») et dans l'*Enquête sur l'entendement humain* (1748, sections IV « Doutes sceptiques touchant les opérations de l'entendement » et V « Solution sceptique de ces doutes »).

**Le raisonnement de Hume** peut être reconstruit ainsi :

1. Tous nos raisonnements sur les questions de fait reposent sur la relation de **cause à effet** : nous attendons d'un effet qu'il suive sa cause, parce que nous avons observé leur **conjonction constante**.
2. Or cette inférence n'est pas **a priori** : on ne peut déduire l'effet de la cause par simple analyse des concepts. Le feu *pourrait* ne pas brûler ; rien dans l'idée de feu ne contient nécessairement l'idée de brûlure.
3. Elle repose donc sur l'**expérience** : c'est parce que le passé a toujours été ainsi que nous attendons qu'il continue ainsi.
4. Mais cette attente suppose un principe : **le cours de la nature continuera d'être uniforme** (principe d'uniformité de la nature, *PUN*). Or ce principe n'est pas lui-même connaissable : ni par intuition, ni par démonstration (le contraire n'est pas contradictoire), ni par expérience — car pour l'établir par expérience, il faudrait déjà supposer que l'expérience passée renseigne sur l'avenir, c'est-à-dire **supposer l'induction**.
5. Conclusion : l'induction ne peut pas être **justifiée rationnellement**. Elle est un effet de l'**habitude** (*custom*) et de l'imagination : après une conjonction répétée, l'esprit contracte une disposition à passer de l'impression à l'idée, et ce passage *est* la croyance. « Toutes les inférences de l'expérience ne sont donc pas des effets du raisonnement, mais de la coutume » (paraphrase de *Traité* I, iii, 6).

**La circularité** est le cœur du problème : justifier l'induction par l'expérience, c'est déjà utiliser l'induction ; justifier le PUN par la raison, c'est postuler ce qu'il faut prouver. Hume ne conclut pas au scepticisme pratique : la nature en nous est plus forte que la réflexion, et l'habitude est « le grand guide de la vie ». Son scepticisme est **mitigé** : il limite la prétention de la raison, non la croyance elle-même.

### Les réponses

- **Popper : refuser l'induction.** Il n'y a pas de logique inductive ; la science procède par **conjectures et réfutations** déductives. On ne passe pas du particulier au général par généralisation, on propose une hypothèse et on tente de la réfuter. La scientificité se mesure à la **réfutabilité**, non au degré de confirmation. Voir [[Concepts/Réfutabilité|Réfutabilité]] et [[Auteurs/Popper|Popper]].
- **Carnap : construire une logique inductive.** Dans *Logical Foundations of Probability* (1950), Carnap veut formaliser la **confirmation** : la probabilité inductive *c*(*h*, *e*) mesure le degré de soutien qu'une hypothèse *h* reçoit d'un ensemble de données *e*. Ce n'est pas une probabilité fréquentiste, mais une **probabilité logique** ou épistémique. Le programme est rigoureux mais rencontre deux difficultés : le choix de la fonction de confirmation (il y en a une infinité, cf. *The Continuum of Inductive Methods*, 1952) et la dépendance à l'égard du langage descriptif choisi.
- **Reichenbach : justification pragmatique.** Dans *Experience and Prediction* (1938), Reichenbach admet qu'on ne peut pas prouver que l'induction réussira, mais soutient que si une méthode de prévision réussit, l'induction réussira aussi : il faut parier sur elle, comme on parie sur la méthode qui a le plus de chances de mener au but. C'est une justification **pragmatique**, non théorique.
- **Goodman : le nouveau problème de l'induction.** Dans *Fact, Fiction, and Forecast* (1955), Goodman montre que même si l'on accordait le PUN, il resterait à savoir **quels prédicats** sont projetables. Toutes les émeraudes observées sont vertes ; elles sont aussi « vleuges » (vertes avant l'an 2000, bleues après). Les deux généralisations sont également confirmées par les mêmes données, mais l'une est projetable, l'autre non. La confirmation n'est donc pas une simple affaire de forme logique : elle dépend de nos **pratiques** et de nos catégories.
- **Solomonoff : une théorie algorithmique de l'induction** (mention prudente). Dans « A Formal Theory of Inductive Inference » (*Information and Control*, 1964), Solomonoff propose une probabilité *a priori* universelle fondée sur la complexité algorithmique : les hypothèses les plus simples (les plus courtes à décrire) sont privilégiées. Ce programme, prolongé par la théorie de la description la plus courte (MDL) et par l'*AIXI* de Hutter, montre qu'une induction **idéale** est définissable. Mais il ne résout pas le problème philosophique : la priorité de la simplicité est un **choix** normatif, et la mesure est **non calculable** en pratique. ⚠️ À vérifier pour les développements techniques récents.

### Induction, déduction, abduction (Peirce)

Charles Sanders Peirce distingue trois modes d'inférence (« Deduction, Induction, and Hypothesis », 1878 ; puis la notion d'**abduction** à partir des années 1900) :

| Mode | Direction | Statut |
|---|---|---|
| **Déduction** | de la règle au cas, puis au résultat | nécessaire : si les prémisses sont vraies, la conclusion l'est |
| **Induction** | du cas au résultat, puis à la règle | probable : généralise et teste |
| **Abduction** | du résultat à la règle, en passant par l'hypothèse | plausible : invente l'hypothèse explicative |

L'abduction est l'inférence qui **produit** l'hypothèse (« ce fait surprenant serait expliqué si *H* était vrai ») ; l'induction la **teste** et l'étend ; la déduction en **tire** les conséquences. Peirce considère que la science combine les trois, et que l'induction purement énumérative est la plus faible. Cette tripartition est souvent reprise aujourd'hui sous le nom d'**inférence à la meilleure explication** (Lipton, *Inference to the Best Explanation*, 1991).

## Distinctions

- **Induction vs déduction** : la déduction est **non ampliante** (la conclusion est contenue dans les prémisses) et **nécessaire** ; l'induction est **ampliante** et **probable**. Une déduction valide ne peut pas avoir de prémisses vraies et de conclusion fausse ; une induction peut.
- **Induction vs abduction** : l'induction **généralise** ou **confirme** à partir de cas ; l'abduction **explique** un fait en proposant une hypothèse. L'abduction est créatrice, l'induction est évaluative.
- **Induction vs inférence statistique** : l'induction statistique est un cas particulier, avec un cadre mathématique (échantillonnage, estimation, tests) ; elle ne résout pas le problème de Hume, elle le rend calculable sous des hypothèses.
- **Problème de Hume vs problème de Goodman** : le premier porte sur la **justification** de la généralisation ; le second sur le **choix des propriétés** à généraliser.
- **Induction psychologique vs induction normative** : Hume décrit un mécanisme causal (l'habitude) ; la question « l'induction est-elle rationnelle ? » est normative. Confondre les deux fait croire que Hume « résout » le problème alors qu'il l'**explique** psychologiquement.

## Œuvres et passages

- **Hume, *Traité de la nature humaine*** (1739-1740), I, iii, 6 : l'inférence de l'impression à l'idée, la coutume, la croyance.
- **Hume, *Enquête sur l'entendement humain*** (1748), sections IV-V : les doutes sceptiques et leur solution naturelle.
- **Popper, *Logik der Forschung*** (1934) et *Conjectures and Refutations* (1963) : critique de l'induction, méthode hypothético-déductive.
- **Carnap, *Logical Foundations of Probability*** (1950) ; *The Continuum of Inductive Methods* (1952).
- **Reichenbach, *Experience and Prediction*** (1938) : justification pragmatique.
- **Goodman, *Fact, Fiction, and Forecast*** (1955) : « The New Riddle of Induction ».
- **Peirce, « Deduction, Induction, and Hypothesis »** (1878) : tripartition des inférences.
- **Solomonoff, « A Formal Theory of Inductive Inference »** (1964) : induction algorithmique. ⚠️ À vérifier pour les détails techniques.

## Objections / controverses

1. **Objection de la circularité irréductible** : toute tentative de fonder l'induction la présuppose. Popper en conclut qu'il faut y renoncer ; Carnap qu'il faut la reconstruire comme logique du probable ; Reichenbach qu'il faut l'accepter pragmatiquement. Aucune réponse ne fait l'unanimité.
2. **Objection de la description psychologique** : Hume explique **pourquoi** nous induisons (habitude), non **si** nous avons raison de le faire. Le passage du descriptif au normatif est illégitime.
3. **Objection de la sous-détermination** : plusieurs généralisations incompatibles peuvent être également confirmées par les mêmes données (Goodman). Le choix entre elles dépend de la simplicité, de la fécondité, des intérêts — donc de critères non purement logiques.
4. **Objection de la théorie chargée d'observation** : l'induction suppose des faits bruts, mais toute observation est déjà informée par une théorie (Hanson, Kuhn). Les « prémisses » de l'induction ne sont jamais pures.
5. **Objection de la pratique scientifique** : les sciences utilisent des inférences amplifiantes (statistique, modélisation, apprentissage automatique) qui ne se réduisent ni à l'énumération ni à la réfutation. Le débat Hume-Popper-Carnap laisse hors champ une grande partie de la rationalité scientifique effective.
6. **Objection de la simplicité** : les solutions algorithmiques (Solomonoff, MDL) déplacent le problème : elles supposent que le monde est simple ou compressible, ce qui est une thèse métaphysique, non un résultat.

## Niveaux de discours

- **Ce que dit Hume** : l'induction n'est pas fondée en raison ; elle est un effet de l'habitude. Il ne dit pas qu'il faut cesser d'induire.
- **Ce que dit Popper** : il n'y a pas de logique inductive ; la science est déductive et critique.
- **Ce que dit Carnap** : il y a une logique **partielle** de l'induction, celle de la confirmation.
- **Ce que dit le sens commun** : « l'induction, c'est généraliser » — vrai, mais le problème est de savoir si cette généralisation est **justifiée**, et comment.
- **Ce que dit la vulgarisation** : « la science prouve par l'expérience » — c'est précisément la thèse que Hume rend problématique.

## Réseau

- **Auteurs** : [[Auteurs/Hume|Hume]] (source du problème), [[Auteurs/Popper|Popper]] (refus de l'induction), [[Auteurs/Comte|Comte]] (positivisme et généralisation), [[Auteurs/Bachelard|Bachelard]] (rupture avec l'observation immédiate), [[Auteurs/Kant|Kant]] (jugements synthétiques a priori et fondation de l'objectivité), [[Auteurs/Aristote|Aristote]] (*epagoge* et science démonstrative).
- **Notions** : [[Notions/Science|Science]] (méthode et preuve), [[Notions/Vérité|Vérité]] (vérité et probabilité), [[Notions/Raison|Raison]] (rationalité de l'inférence), [[Notions/Nature|Nature]] (uniformité de la nature).
- **Concepts** : [[Concepts/Réfutabilité|Réfutabilité]] (réponse poppérienne), [[Concepts/Paradigme|Paradigme]] (rôle des cadres théoriques), [[Concepts/Objectivité|Objectivité]] (objectivité de la preuve), [[Concepts/Idéologie|Idéologie]] (croyances non testées).
- **Repères** : [[Repères/Croire - Savoir|Croire - Savoir]] (croyance et justification), [[Repères/Cause - Fin|Cause - Fin]] (causalité humienne), [[Repères/Universel - Particulier|Universel - Particulier]] (le passage du cas à la loi), [[Repères/En fait - En droit|En fait - En droit]] (l'induction pratiquée vs l'induction justifiée).
