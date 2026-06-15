import bibtexparser
import shutil


def main():
    with open("my_publications.bib") as fp:
        bib_database = bibtexparser.load(fp) #[bp.parseEntry(x) for x in bp.splitSource(fp.read())]
    #print(bib_database.entries)
    for entry in bib_database.entries:
        venue = ""
        if 'year' not in entry:
            print("Skipping", entry['title'], "no year")
            continue
        if 'journal' not in entry:
            if 'booktitle' in entry:
                venue = entry['booktitle']
            else:
                print("Skipping", entry['title'], "no journal and no booktitle")
                print(entry)
            continue
        else:
            venue = entry['journal']
        with open(f"_publications/{entry['year']}-{entry['title'].replace(' ', '_')}.md", "w") as fp:
            content = '''---
title: "{title}"
authors: {authors}
collection: publications
date: {date}
venue: '{venue}'
---
'''.format(title=entry['title'],authors=entry['author'], date=entry['year']+"-01-01", venue=venue)
            fp.write(content)


if __name__=="__main__":
    main()
