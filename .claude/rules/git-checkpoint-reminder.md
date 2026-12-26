# Git-Checkpoint anbieten

Damit die Historie nachvollziehbar bleibt, wird zeitnah nach jedem Vorhaben committet. Hooks feuern in dieser Umgebung nicht zuverlässig, deshalb ist es eine Verhaltensregel.

- Ist ein Vorhaben abgeschlossen (Ingest, Fix, Migration, Skill-, Rule- oder Skriptänderung), biete am Ende deiner Antwort in einem Satz an, es zu committen, und nenne, was der Commit enthielte.
- Sagt der Nutzer Ja, führe den Skill `git-checkpoint` aus. Seine Bestätigung vor dem Commit bleibt Pflicht; ohne Ja wird nichts committet.
- Kein Angebot mitten in einer Arbeit und keines, wenn nichts Ungesichertes vorliegt. Ein übergangenes Angebot wiederholst du erst nach dem nächsten Vorhaben.
- Liegen auch ältere Änderungen oder nicht gepushte Commits vor (`git status --short`, `git log @{u}..HEAD`), nenne das in einem Satz. Push nie selbst.
