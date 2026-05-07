import os

replacements = {
    'Animal Care': 'Pet_AnimalHospitalCare_System',
    'Hospet_animal_care': 'Pet_AnimalHospitalCare_System',
    'HOSPET': 'Pet_AnimalHospitalCare_System',
    'HosPet': 'Pet_AnimalHospitalCare_System',
    'HOS</span>PET': 'Pet_Animal</span>HospitalCare_System'
}

def replace_in_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    new_content = content
    for old, new in replacements.items():
        new_content = new_content.replace(old, new)
        
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated {filepath}')

# Update templates
for root, _, files in os.walk('templates'):
    for file in files:
        if file.endswith('.html'):
            replace_in_file(os.path.join(root, file))

# Update app.py
replace_in_file('app.py')

# Update test_app.py
replace_in_file('test_app.py')

# Update README.md
with open('README.md', 'w', encoding='utf-8') as f:
    f.write('# Pet_AnimalHospitalCare_System\n')

print('Done')
