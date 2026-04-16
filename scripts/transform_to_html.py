#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 18:14:32 2025

@author: anushree
"""

import os
from lxml import etree

# Directories
xml_dir = "../xml"
xslt_path = "../xsl/movie_to_html.xsl"
html_dir = "../html"
os.makedirs(html_dir, exist_ok=True)

# Load XSLT
with open(xslt_path, 'rb') as f:
    xslt_doc = etree.parse(f)
transform = etree.XSLT(xslt_doc)

# Apply transformation to each XML file
for filename in os.listdir(xml_dir):
    if filename.endswith(".xml"):
        xml_path = os.path.join(xml_dir, filename)
        with open(xml_path, 'rb') as f:
            xml_doc = etree.parse(f)

        result = transform(xml_doc)
        output_path = os.path.join(html_dir, filename.replace(".xml", ".html"))
        with open(output_path, 'wb') as out_file:
            out_file.write(etree.tostring(result, pretty_print=True, encoding='UTF-8'))

        print(f"✅ Transformed {filename} → {output_path}")
