def find_duplicates(lines):
    seen = set()
    duplicates = []
    clean = []
    for i in range(len(lines)):
        name = " ".join(lines[i].split(",")[0].split()).lower()
        if name in seen:
            duplicates.append(i + 1)
        else:
            seen.add(name)
            clean.append(lines[i])
    return duplicates,clean




