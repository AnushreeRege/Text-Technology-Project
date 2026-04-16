#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 18:13:15 2025

@author: anushree
"""

import os
from lxml import etree

# Paths
xsd_path = "../xsd/movie_schema.xsd"
xml_dir = "../xml"

# Load and parse schema
with open(xsd_path, 'rb') as f:
    schema_doc = etree.parse(f)
schema = etree.XMLSchema(schema_doc)

# Validate each XML file
for filename in os.listdir(xml_dir):
    if filename.endswith(".xml"):
        xml_path = os.path.join(xml_dir, filename)
        with open(xml_path, 'rb') as f:
            try:
                doc = etree.parse(f)
                schema.assertValid(doc)
                print(f"✅ {filename} is valid.")
            except etree.DocumentInvalid as e:
                print(f"❌ {filename} is invalid:")
                print(e)
            except Exception as e:
                print(f"⚠️ Error parsing {filename}: {e}")
