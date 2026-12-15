"""Projektstatistik für den Management-Bericht (Abschnitt 5.2).

Berechnet aus der Git-Historie eines Branches:
  1. Commits und geänderte Zeilen je Person (ohne Merge-Commits),
  2. Merge-Commits je Person (integrierte Pull Requests),
  3. Commits je Kalenderwoche und Person,
  4. Codezuwachs über die Zeit (Zeilen je Kategorie, kumuliert je Woche),
  5. Hauptbeitragende je Datei (heutiger Stand laut ``git blame``).

Aufruf im Wurzelverzeichnis des Repositorys::

    python tools/projektstatistik.py            # wertet origin/main aus
    python tools/projektstatistik.py --ref main --out docs/management

Ausgabe: ``statistik.md`` (Tabellen) und ``codezuwachs.png`` (Diagramm) im Ausgabeordner.
Benötigt nur Git und Python 3.10+; das Diagramm zusätzlich ``matplotlib``.
"""

import argparse
import subprocess
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

# Git-Namen bzw. E-Mail-Adressen → Person im Bericht.
ALIASES = {
    'muhammedasifshahulhameed': 'Asif',
    'muhammed-asif.shahul-hameed@stud.hs-flensburg.de': 'Asif',
    'Bennet Schalow': 'Bennet',
    'Bennet': 'Bennet',
    'AnilD-00': 'Anil',
    'Anil Duth': 'Anil',
    'mahdifazeli46-ux': 'Mahdi',
    'Mahdi Fazeli': 'Mahdi',
    'Claude': 'Claude (KI, über Asifs Konto)',
}
PERSONS = ['Asif', 'Bennet', 'Anil', 'Mahdi', 'Claude (KI, über Asifs Konto)']
TEXT_SUFFIXES = {
    '.py',
    '.html',
    '.css',
    '.js',
    '.md',
    '.puml',
    '.yml',
    '.yaml',
    '.toml',
    '.txt',
    '.sh',
    '.cfg',
}


def git(*args):
    """Führt einen Git-Befehl aus und gibt die Standardausgabe als Text zurück."""
    return subprocess.run(['git', *args], check=True, capture_output=True, text=True).stdout


def person(name, email=''):
    """Ordnet Git-Name bzw. E-Mail einer Person zu; Unbekannte behalten ihren Git-Namen."""
    return ALIASES.get(name) or ALIASES.get(email) or name


def category(path):
    """Ordnet eine Datei einer Kategorie für den Codezuwachs zu."""
    if path.startswith('tests/') or '/tests' in path or Path(path).name.startswith('test'):
        return 'Tests'
    if path.startswith('docs/') or path.endswith('.md'):
        return 'Dokumentation'
    if path.endswith(('.py', '.html', '.css', '.js')):
        return 'Anwendungscode'
    return 'Konfiguration'


def commits(ref):
    """Liest alle Nicht-Merge-Commits mit Datum, Person und Zeilen je Datei (numstat)."""
    out = git('log', ref, '--no-merges', '--numstat', '--date=short', '--format=@@%H|%ad|%an|%ae')
    result, current = [], None
    for line in out.splitlines():
        if line.startswith('@@'):
            sha, day, name, email = line[2:].split('|')
            current = {'day': date.fromisoformat(day), 'who': person(name, email), 'files': []}
            result.append(current)
        elif line.strip() and current is not None:
            added, deleted, path = line.split('\t', 2)
            if added != '-':  # Binärdateien (Bilder, PDF) zählen nicht als Zeilen
                current['files'].append((int(added), int(deleted), path))
    return result


def merges(ref):
    """Zählt Merge-Commits (integrierte Pull Requests) je Person."""
    out = git('log', ref, '--merges', '--format=%an|%ae')
    return Counter(person(*line.split('|')) for line in out.splitlines() if line)


def blame_owners(ref):
    """Bestimmt je Textdatei die Person mit den meisten heutigen Zeilen (git blame)."""
    owners = {}
    for path in git('ls-tree', '-r', '--name-only', ref).splitlines():
        if Path(path).suffix not in TEXT_SUFFIXES:
            continue
        lines = Counter()
        name = email = ''
        for row in git('blame', '--line-porcelain', ref, '--', path).splitlines():
            if row.startswith('author '):
                name = row[7:]
            elif row.startswith('author-mail '):
                email = row[12:].strip('<>')
                lines[person(name, email)] += 1
        if lines:
            who, count = lines.most_common(1)[0]
            owners[path] = (who, count, sum(lines.values()))
    return owners


def week_label(day):
    """Liefert die ISO-Kalenderwoche als Text, z. B. ``KW 46``."""
    return f'KW {day.isocalendar().week:02d}'


def table(header, rows):
    """Erzeugt eine Markdown-Tabelle."""
    lines = ['| ' + ' | '.join(header) + ' |', '|' + '---|' * len(header)]
    lines += ['| ' + ' | '.join(str(c) for c in row) + ' |' for row in rows]
    return '\n'.join(lines)


def main():
    """Liest die Git-Historie und schreibt Tabellen und Diagramm in den Ausgabeordner."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        '--ref', default='origin/main', help='auszuwertender Branch (Standard: origin/main)'
    )
    parser.add_argument('--out', default='docs/management', help='Ausgabeordner')
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    data = commits(args.ref)
    head = git('log', '-1', args.ref, '--format=%h, %ad', '--date=format:%d.%m.%Y %H:%M').strip()
    total = len(data)
    md = [
        '# Projektstatistik ShiftPlanner\n\n'
        f'Erzeugt mit `tools/projektstatistik.py` aus `{args.ref}` '
        f'(letzter Commit {head}). Merge-Commits sind in 1 und 3 nicht enthalten; '
        'Binärdateien (Bilder, PDF) zählen nicht als Zeilen.\n'
    ]

    # 1 Commits und Zeilen je Person
    per = defaultdict(lambda: [0, 0, 0, set()])
    for c in data:
        p = per[c['who']]
        p[0] += 1
        p[1] += sum(a for a, _, _ in c['files'])
        p[2] += sum(d for _, d, _ in c['files'])
        p[3].add(c['day'])
    merged = merges(args.ref)
    rows = []
    for who in PERSONS + sorted(set(per) - set(PERSONS)):
        n, add, dele, days = per[who]
        rows.append(
            [
                who,
                n,
                f'{100 * n / total:.0f} %',
                len(days),
                f'{add:,}'.replace(',', '.'),
                f'{dele:,}'.replace(',', '.'),
                merged.get(who, 0),
            ]
        )
    md.append('## 1 Commits und Zeilen je Person\n')
    md.append(
        table(
            [
                'Person',
                'Commits',
                'Anteil',
                'Tage mit Commits',
                'Zeilen hinzugefügt',
                'Zeilen gelöscht',
                'Merges (integrierte PRs)',
            ],
            rows,
        )
    )

    # 2 Commits je Kalenderwoche
    first, last = min(c['day'] for c in data), max(c['day'] for c in data)
    weeks = sorted(
        {
            (d.isocalendar().year, d.isocalendar().week)
            for d in (date.fromordinal(o) for o in range(first.toordinal(), last.toordinal() + 1))
        }
    )
    grid = defaultdict(Counter)
    for c in data:
        iso = c['day'].isocalendar()
        grid[(iso.year, iso.week)][c['who']] += 1
    rows = [
        [f'KW {w:02d}']
        + [grid[(y, w)].get(p, 0) or '–' for p in PERSONS]
        + [sum(grid[(y, w)].values())]
        for y, w in weeks
    ]
    md.append('\n## 2 Commits je Kalenderwoche und Person\n')
    md.append(table(['Woche'] + PERSONS + ['Summe'], rows))
    empty = [yw for yw in weeks if not grid[yw]]
    md.append(
        '\nWochen ohne Commit: ' + (', '.join(f'KW {w:02d}' for _, w in empty) or 'keine') + '.'
    )

    # 3 Codezuwachs über die Zeit
    cats = ['Anwendungscode', 'Tests', 'Dokumentation', 'Konfiguration']
    growth = defaultdict(Counter)
    for c in data:
        iso = c['day'].isocalendar()
        for add, dele, path in c['files']:
            growth[(iso.year, iso.week)][category(path)] += add - dele
    cum, rows, series = Counter(), [], defaultdict(list)
    for y, w in weeks:
        cum.update(growth[(y, w)])
        rows.append(
            [f'KW {w:02d}']
            + [f'{cum[k]:,}'.replace(',', '.') for k in cats]
            + [f'{sum(cum[k] for k in cats):,}'.replace(',', '.')]
        )
        for k in cats:
            series[k].append(cum[k])
    md.append('\n## 3 Codezuwachs über die Zeit (Zeilen, kumuliert am Ende der Woche)\n')
    md.append(table(['Woche'] + cats + ['Summe'], rows))
    try:
        import matplotlib

        matplotlib.use('Agg')
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(8, 4))
        labels = [f'KW {w:02d}' for _, w in weeks]
        ax.stackplot(
            range(len(labels)),
            [series[k] for k in cats],
            labels=cats,
            colors=['#1F3A5F', '#4F7CAC', '#A9C3DE', '#D9D9D9'],
        )
        ax.set_xticks(range(len(labels)), labels, rotation=45)
        ax.set_ylabel('Zeilen (kumuliert)')
        ax.set_title('Codezuwachs ShiftPlanner je Kalenderwoche')
        ax.legend(loc='upper left', frameon=False)
        ax.spines[['top', 'right']].set_visible(False)
        fig.tight_layout()
        fig.savefig(out / 'codezuwachs.png', dpi=150)
        md.append('\n![Codezuwachs je Kalenderwoche](codezuwachs.png)')
    except ImportError:
        md.append('\n(Diagramm übersprungen: matplotlib nicht installiert.)')

    # 4 Hauptbeitragende je Datei
    owners = blame_owners(args.ref)
    count = Counter(who for who, _, _ in owners.values())
    lines = Counter()
    for who, n, _ in owners.values():
        lines[who] += n
    md.append('\n## 4 Hauptbeitragende je Datei (heutiger Stand, `git blame`)\n')
    md.append(
        table(
            ['Person', 'Dateien als Hauptbeitragende/r', 'davon Zeilen'],
            [[p, count.get(p, 0), f'{lines.get(p, 0):,}'.replace(',', '.')] for p in PERSONS],
        )
    )
    md.append('\n### Je Datei\n')
    md.append(
        table(
            ['Datei', 'Hauptbeitragende/r', 'Anteil der Zeilen'],
            [
                [f'`{path}`', who, f'{100 * n / tot:.0f} % von {tot}']
                for path, (who, n, tot) in sorted(owners.items())
            ],
        )
    )

    (out / 'statistik.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    print(f'geschrieben: {out / "statistik.md"}')


if __name__ == '__main__':
    main()
