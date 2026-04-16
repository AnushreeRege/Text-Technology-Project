import os
import spacy
import xml.etree.ElementTree as ET
import csv
import re


def load_metadata(filepath):
    metadata = {}
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter='\t')
        for row in reader:
            if len(row) < 9:
                continue  # skip incomplete rows

            movie_id = row[0].strip()
            title = row[2].strip() if row[2].strip() else "Unknown Title"
            year = row[3].strip()[:4] if row[3].strip() else "Unknown Year"
            genres_raw = row[8]

            # Extract genre names from the genre dictionary string
            genre_matches = re.findall(r'"\s*:\s*"([^"]+)"', genres_raw)
            genre_str = ", ".join(genre_matches) if genre_matches else "Unknown Genre"

            metadata[movie_id] = {
                "title": title,
                "year": year,
                "genre": genre_str
            }

    return metadata

metadata = load_metadata("../data/movie.metadata.tsv")

nlp = spacy.load("en_core_web_sm")
nlp.max_length = 2_000_000

input_dir = "../data"
output_dir = "../xml"
os.makedirs(output_dir, exist_ok=True)

for filename in os.listdir(input_dir):
    if filename.endswith(".txt"):
        file_path = os.path.join(input_dir, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            plot_text = f.read()
            if len(plot_text) > 1_000_000:
                print(f"⚠️ Skipping {filename} (too long)")
                continue

        movie_id = filename.replace(".txt", "")
        meta = metadata.get(movie_id, {
            'title': movie_id,
            'year': "Unknown",
            'genre': "Unknown"
        })

        doc = nlp(plot_text)

        movie_el = ET.Element("movie", title=meta['title'], year=meta['year'], genre=meta['genre'])

        plot_el = ET.SubElement(movie_el, "plot")
        last_index = 0
        for ent in doc.ents:
            if ent.label_ in ["PERSON", "ORG", "GPE"]:
                if ent.start_char > last_index:
                    text_chunk = doc.text[last_index:ent.start_char]
                    ET.SubElement(plot_el, "text").text = text_chunk
                entity_el = ET.SubElement(plot_el, "entity", type=ent.label_)
                entity_el.text = ent.text
                last_index = ent.end_char
        if last_index < len(doc.text):
            ET.SubElement(plot_el, "text").text = doc.text[last_index:]

        tree = ET.ElementTree(movie_el)
        xml_filename = os.path.join(output_dir, f"{movie_id}.xml")
        tree.write(xml_filename, encoding="utf-8", xml_declaration=True)

        print(f"✅ Created XML: {xml_filename}")
