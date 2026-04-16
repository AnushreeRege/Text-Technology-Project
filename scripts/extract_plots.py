#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 18:02:26 2025

@author: anushree
"""

import os

input_file = "../data/plot_summaries.txt"
output_dir = "../data"
os.makedirs(output_dir, exist_ok=True)

with open(input_file, "r", encoding="utf-8") as file:
    for i, line in enumerate(file):
        movie_id, plot = line.strip().split("\t")
        with open(f"{output_dir}/{movie_id}.txt", "w", encoding="utf-8") as out:
            out.write(plot)
        if i == 9:  # take 10 plots for testing
            break
print("✅ Extracted 10 movie plots to data/")
