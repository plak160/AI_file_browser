import os
import wikipedia
import zipfile

kategorie = {
    'technologia': [
        'Sztuczna inteligencja', 'Algorytm', 'Komputer', 'Programowanie', 'Internet',
        'Robotyka', 'Uczenie maszynowe', 'System operacyjny', 'Bezpieczeństwo sieciowe', 'Blockchain'
    ],
    'medycyna': [
        'Medycyna', 'Choroba', 'Onkologia', 'Kardiologia', 'Neurologia',
        'Farmakologia', 'Psychiatria', 'Epidemiologia', 'Anatomia', 'Stomatologia'
    ],
    'historia': [
        'Historia Polski', 'II wojna światowa', 'Rewolucja francuska', 'Bitwa pod Grunwaldem', 'Zimna wojna',
        'Powstanie warszawskie', 'Zabory Polski', 'Napoleon Bonaparte', 'Holokaust', 'Rozbiory Polski'
    ],
    'kino': [
        'Film', 'Reżyseria', 'Aktor', 'Kinematografia', 'Oscary',
        'Film animowany', 'Hollywood', 'Polskie kino', 'Scenariusz filmowy', 'Cannes'
    ],
    'sport': [
        'Piłka nożna', 'Koszykówka', 'Igrzyska olimpijskie', 'Lekkoatletyka', 'Sportowiec',
        'Skoki narciarskie', 'Sport w Polsce', 'Tenis ziemny', 'Boks', 'Trening sportowy'
    ]
}

output_dir = "artykuly_wiki"
os.makedirs(output_dir, exist_ok=True)
wikipedia.set_lang("pl")

for kategoria, hasla in kategorie.items():
    for haslo in hasla:
        try:
            content = wikipedia.page(haslo).content
            fname = f"{kategoria}_{haslo.replace(' ', '_')}.txt"
            with open(os.path.join(output_dir, fname), "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Downloaded: {haslo}")
        except Exception as e:
            print(f"Error with {haslo}: {e}")

with zipfile.ZipFile("artykuly_wiki.zip", "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, _, files in os.walk(output_dir):
        for file in files:
            path = os.path.join(root, file)
            zipf.write(path, arcname=os.path.relpath(path, output_dir))

print("\n Zipped to: artykuly_wiki.zip")
