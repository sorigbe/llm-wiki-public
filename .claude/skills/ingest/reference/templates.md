# Templates

Der Bauplan: was in einer Notiz jeder Form steht. Diese Datei hält die Pflichtteile und die Abschnitte, die für mehrere Formen gelten. Das Gerüst jeder einzelnen Form steht in `templates/<form>.md`. Welche Form eine Notiz hat, wie sie heißt und welches Frontmatter sie trägt, regeln `formen.md`, `.claude/rules/notiz-namen.md` und `.claude/rules/notiz-frontmatter.md`. Was eine eigene Notiz wird, welche Form sie hat und was der **Kern** jeder Form ist, regeln die Dateien `klassifikation-*.md`. Wie formuliert wird, regeln die Schreibregeln (`schreibregeln.md`). Überschriften in `{…}` richten sich nach dem Inhalt, die übrigen gehören zum Gerüst.

## Didaktischer Auftrag

Das Gerüst sichert den fachlichen Kern. Als Autor entscheidest du, welcher Gedankenschritt den Zugang öffnet. Wo es dem Verständnis hilft, erkläre, warum etwas funktioniert, welche Annahme es trägt oder was sich unter anderen Bedingungen ändert. Wähle dafür die einfachste tragfähige Erklärung. Oft reicht ein Satz im Beispiel. Gib einer Idee einen eigenen Abschnitt, wenn sie Raum braucht oder gezielt nachschlagbar sein soll. Vermeide Wiederholungen.

## Gliederung aller Notizformen

Titel und Hauptabschnitte stehen gleichrangig auf Ebene 2 (`## {Notizname}`, `## Motivation`, `## Definition`). So lässt sich jeder Abschnitt in Obsidian einzeln einklappen. Echte Unterabschnitte beginnen mit `###`, weitere Ebenen nur bei Bedarf. Verwende kurze, inhaltliche Überschriften ohne Frageform. Fettdruck im Fließtext dient nur der Hervorhebung.

Das gilt beim Anlegen und vollständigen Neuschreiben. Bei punktuellen Ergänzungen bleibt die übrige Gliederung erhalten. Prüfe bei umbenannten Abschnitten auch Links und Einbettungen auf diese Abschnitte.

## Pflichtteile

Der fachliche Kern und die quellenabhängigen Abschnitte folgen `klassifikation-kerne.md`. Erklärungen darfst du nach den Schreibregeln ergänzen. Die Pflichtteile und ihre Überschriften bleiben erhalten. Optionale Inhalte kannst du einbetten, zusammenführen oder weglassen. Freie Abschnitte sind erlaubt. Leere Überschriften entfallen. Fehlt in der Quelle ein Beispiel, entwickle selbst eines (Stubs ausgenommen).

- **`fakt`:** der erste Fachabschnitt nach dem Titel, der die Kernaussage trägt (`begriff`: Definition, `formel`: Formel mit dem Abschnitt „Grundidee und Interpretation“, `notation`: Bedeutung, `werkzeug`: Verwendung, `regelwerk`: Geltungsbereich), dazu die Umschreibung in einfachen Worten, wo das Gerüst sie vorsieht, und ein Beispiel mit echten Werten.
- **`konzept`:** ein Beispiel mit echten Werten (außer bei `fall`, der selbst eines ist) und die Motivation (nicht bei `fall`). Bei `problem` kommen „Gegeben und gesucht“ und „Bedingungen“ dazu.
- **`prozedur`:** die Motivation (wofür, wann man es einsetzt und wann nicht), der Ablauf (Vorgehen, Phasen oder Lösung) und ein durchgespieltes Beispiel (→ Schreibregeln, Beispiele).
- **`thema`** entwickelt ein mentales Modell mit Orientierung, inneren Zusammenhängen, einem durchgehenden Beispiel und fachlichen Verbindungen. Die Gliederung ist frei (→ `templates/thema.md`).

## Grenzen oder Gegenbeispiel

Der Abschnitt ist nur Pflicht, wenn die Quelle dazu etwas hergibt **oder** eine Verwechslung naheliegt, vor der er schützt (→ `klassifikation-typ-und-form.md`, 8). Im zweiten Fall darf er aus eigenem Wissen stammen. Sonst entfällt er, auch wenn er im Gerüst steht. Dazu zählen alle Abschnitte dieser Art („Grenzen“, „Grenzen und Abwägungen“, „Gegenbeispiel“, „Abgrenzung“). `ops/check.py` prüft ihn nicht; ob er fehlt oder bloß Füllung ist, ist ein Urteil.

## Einleitung (Konzept und Prozedur)

Der erste Absatz trägt keine Beschriftung und sagt, *was* es ist. Er hat drei bis fünf Sätze und keine Formel. Reichen fünf Sätze nicht, prüfst du, ob mehr als eine Einheit in der Notiz steckt (→ `klassifikation-schneiden.md`, 1a). Unterarten und Varianten derselben Einheit zählen nicht dazu. Danach folgt der Abschnitt Motivation, der das *Warum* trägt; die Einleitung wiederholt es nicht. Fakten haben keine solche Einleitung, sie beginnen direkt mit dem ersten Fachabschnitt.

**Was sie sagt und für wen sie geschrieben ist, hängt vom Typ ab:**

- **Bei Konzepten sagt sie die Kernidee und muss ohne Vorwissen verständlich sein.** Sie ist für jemanden geschrieben, der das Thema noch nicht kennt, und enthält keinen Fachbegriff, der selbst erst erklärt werden müsste. Begriffe aus anderen Notizen sind erlaubt, wenn sie verlinkt sind.
- **Bei Prozeduren sagt sie, was hineingeht und was herauskommt, und darf die Gegenstände des Verfahrens voraussetzen.** Sie ist für jemanden geschrieben, der diese Gegenstände schon kennt, und verlinkt sie (bei „Determinante berechnen“ die quadratische Matrix). Alles andere setzt sie nicht voraus.

## Motivation

Ein eigener Abschnitt (`## Motivation`) direkt nach der Einleitung. Er sagt, *warum* man das braucht und was es bringt, und wiederholt nicht, was die Einleitung schon sagt.

**Für wen sie geschrieben ist, hängt vom Typ ab:**

- **Bei Konzepten muss sie ohne Vorwissen verständlich sein.** Sie ist für jemanden geschrieben, der das Thema noch nicht kennt. Sie beginnt bei einem Problem oder bei etwas schon Bekanntem, und Begriffe, die erst später erklärt werden, kommen nicht vor. Begriffe aus anderen Notizen sind erlaubt, wenn sie verlinkt sind (→ Schreibregeln, Begriffe). Beispiel Stetigkeit: Nicht „Viele Sätze, etwa der Zwischenwertsatz, setzen sie voraus“, denn das setzt Wissen voraus, sondern „Ohne Stetigkeit könnte eine Funktion ohne Vorwarnung springen, und kleine Messfehler hätten große Folgen.“
- **Bei Prozeduren darf sie die Gegenstände voraussetzen, mit denen das Verfahren arbeitet.** Sie ist für jemanden geschrieben, der diese Gegenstände schon kennt, und verlinkt sie (bei „Determinante berechnen“ die quadratische Matrix). Sie sagt, wofür man das Verfahren braucht, wann man es einsetzt und wann nicht. Alles andere setzt sie nicht voraus.

Er nennt, wenn die Quelle es hergibt, die Rolle im Thema (z. B. warum die Analysis Stetigkeit braucht). Sagt die Quelle nichts dazu, schreibst du die Motivation aus eigenem Wissen (→ Schreibregeln, Herkunft). Nicht jede Form hat sie:

| Form | Motivation |
|---|---|
| `begriff`, `notation`, `fall` | nein |
| `formel`, `werkzeug`, `regelwerk` | kein eigener Abschnitt, ein Satz in „Grundidee und Interpretation“, „Verwendung“ oder „Geltungsbereich“ |
| `objekt` | ja, stark: welche Frage oder Schwierigkeit das Objekt löst |
| `satz` | ja: was man damit beweisen oder berechnen kann |
| `modell`, `struktur`, `mechanismus`, `prinzip` | ja: welches Problem es löst, was ohne es schiefgeht |
| `problem` | ja: wo die Aufgabe auftritt und was daran hängt |
| `klassifikation` | ja: wozu man so einteilt, welche Entscheidung daran hängt |
| `vergleich` | ja: die Entscheidungsfrage, die der Vergleich beantwortet |
| alle `prozedur`-Formen | ja: wofür, wann man es einsetzt und wann nicht |

## Definition (Konzept und Prozedur)

Ein eigener Abschnitt (`## Definition`) direkt nach der Motivation. Die Definition steht wortgetreu, so wie die Quelle sie gibt, und wird nie vereinfacht (→ Schreibregeln, Herkunft). Die Vereinfachung steht in der Einleitung. Der Abschnitt gehört zu der Notiz, die vom Definierten handelt, und steht nirgends sonst.

**Ob es ihn gibt, hängt vom Typ ab:**

- **Bei Konzepten** gehört er beim `objekt` immer zum Gerüst. Bei den anderen Formen steht er nur, wenn die Quelle den Gegenstand der Notiz (das Modell, die Struktur, das Prinzip) ausdrücklich definiert.
- **Bei Prozeduren** steht er nur, wenn die Quelle das Verfahren ausdrücklich definiert. Die Schritte stehen im Vorgehen und nicht hier.
- **Bei Fakten** beginnt die Form `begriff` direkt nach dem Titel mit `## Definition`. Die übrigen Faktenformen beginnen mit ihrem jeweiligen Fachabschnitt.

## Zusammenhänge

Ein Zusammenhang ist ein Satz mit Begründung (→ Schreibregeln, Zusammenhänge und Links). Er ist Pflicht, sobald das Wiki eine verwandte Notiz hat, auf die er sich stützt. Wo er steht:

| Typ / Form | Zusammenhang |
|---|---|
| `objekt`, `satz`, `modell`, `struktur`, `prinzip`, `mechanismus`, `vergleich`, `klassifikation`, `problem` | Abschnitt `## Zusammenhänge` mit begründeten Beziehungen wie baut auf, folgt aus, Sonderfall von, Gegenstück zu, jeweils mit Satz |
| `fakt` | Abschnitt `## Verwendung`, wenn die Quelle einen Anwendungsbezug hergibt. Beim Werkzeug steht der Zweck bereits am Anfang, konkrete Verfahren unter `## Einsatz in Verfahren` |
| `prozedur` | Abschnitt `## Benötigt` nennt, welche Objekte, Sätze oder Verfahren das Verfahren voraussetzt, mit Satz. Was eine eigene Notiz hat, wird nicht wiederholt, sondern nur mit dem genannt, was das Verfahren anwendet (→ Schreibregeln, Prozeduren und ihre Sätze) |
| `thema` | an den inhaltlich passenden Stellen der freien Gliederung (→ Gerüst `thema`) |

## Prüfen vor dem Abschluss

- Passt `form` zum Inhalt (`klassifikation-typ-und-form.md` und `klassifikation-schneiden.md`: Typfragen, Trennfragen, Gegenprobe, Rückweg)?
- Steht die Einheit nach dem Zuschnitt richtig (`klassifikation-schneiden.md`, 1a, erste Stufe, die etwas festlegt)? Bei einer eigenen Notiz aus Stufe 3: Kern füllbar, eigener Gehalt, für sich verständlich?
- Hat die Notiz eine Hauptform, und ist ein Abschnitt anderer Art klein?
- Ist der Kern aus der Quelle gefüllt und nicht aus eigenem Wissen?
- Bei `begriff`: Enthält die Notiz eine Begründung, erklärte Beziehungen oder ein Vorgehen? Dann die Form neu prüfen.
- Stehen Titel und Hauptabschnitte auf Ebene 2? Sind alle Pflichtteile vorhanden? Hat die Einleitung bei Konzepten und Prozeduren drei bis fünf Sätze ohne Formel?
- Steht die Motivation, wo die Form sie verlangt, und steht sie für sich, ohne Begriffe, die erst später kommen?
- Wiederholt die Motivation die Einleitung? Dann kürzen: Die Einleitung sagt, was es ist, die Motivation, warum.
- Steht ein Zusammenhang, wo das Wiki eine verwandte Notiz hat?
- Gibt es den Begriff schon unter anderem Namen oder in anderer Form?

## Gerüste je Form

Das Gerüst jeder Form liegt in einer eigenen Datei unter `templates/`. Lies nach der Zerlegung nur die Gerüste der Formen, die du brauchst, und bei der Themen-Notiz `templates/thema.md`.

| Typ | Gerüste |
|---|---|
| `fakt` | `templates/begriff.md` · `templates/formel.md` · `templates/notation.md` · `templates/werkzeug.md` · `templates/regelwerk.md` |
| `konzept` | `templates/objekt.md` · `templates/satz.md` · `templates/modell.md` · `templates/struktur.md` · `templates/klassifikation.md` · `templates/prinzip.md` · `templates/mechanismus.md` · `templates/vergleich.md` · `templates/fall.md` · `templates/problem.md` |
| `prozedur` | `templates/algorithmus.md` · `templates/rechenverfahren.md` · `templates/methode.md` · `templates/anleitung.md` · `templates/muster.md` · `templates/entscheidung.md` |
| `thema` | `templates/thema.md` |
