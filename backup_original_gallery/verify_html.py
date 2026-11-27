for fname in ['index.html', 'wix-embed-section.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    print(f'{fname}: {len(c)} chars')
    print('  TAMBICON:', 'TAMBICON' in c)
    print('  Molecular Oncology:', 'Molecular Oncology' in c)
    print('  Pedigree 2025:', 'Pedigree 2025' in c)
