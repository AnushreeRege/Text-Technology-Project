#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 18:45:42 2025

@author: anushree
"""

import os
import sqlite3
import xml.etree.ElementTree as ET

xml_dir = "../xml"  # adjust if needed
db_path = "movies.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create the movies table
cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id TEXT PRIMARY KEY,
    title TEXT,
    year TEXT,
    genre TEXT,
    plot TEXT
)
""")

# Process XML files
for filename in os.listdir(xml_dir):
    if filename.endswith(".xml"):
        movie_id = filename.replace(".xml", "")
        tree = ET.parse(os.path.join(xml_dir, filename))
        root = tree.getroot()

        title = root.attrib.get("title", "Unknown")
        year = root.attrib.get("year", "Unknown")
        genre = root.attrib.get("genre", "Unknown")

        # Construct plot text
        plot = ""
        for elem in root.find("plot"):
            if elem.tag == "text":
                plot += elem.text or ""
            elif elem.tag == "entity":
                plot += f"<b>{elem.text}</b><span style='color:gray'>[{elem.attrib['type']}]</span>"

        # Insert into DB
        cursor.execute(
            "INSERT OR REPLACE INTO movies (id, title, year, genre, plot) VALUES (?, ?, ?, ?, ?)",
            (movie_id, title, year, genre, plot)
        )

conn.commit()
conn.close()
print(f"✅ Created SQLite DB at: {db_path}")
