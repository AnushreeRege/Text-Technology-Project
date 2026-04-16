
# 🎬 Movie Plot Analyzer – Cluster-Based Narrative Analysis from Plot Summaries

**Movie Plot Analyzer** is a system designed to explore and analyze movie narratives by clustering key elements extracted from HTML plot summaries. It transforms unstructured movie plots into structured XML representations, offering deep insights into recurring narrative patterns and themes.

This tool aims to assist researchers and enthusiasts in understanding plot tropes, character interactions, and thematic clusters across various films.

---

## 🚀 Features

- 🔍 Extracts narrative structures from movie plot HTML files
- 🧠 Generates structured **XML representations** of plot content
- 📁 Supports clustering of tropes and narrative components
- 📊 Provides outputs suitable for further visualization or research

---

## 🧱 Tech Stack

| Component       | Technology      |
|----------------|-----------------|
| Input Format    | HTML            |
| Output Format   | XML             |
| Report          | DOCX, PPTX      |
| Data            | Clustered plot files and trope annotations |

---

## 📂 Project Structure

```
TT_project/
└── TT project/
    ├── Individual Project Report.docx       # Detailed project documentation
    ├── TT project.pptx                      # Project overview presentation
    ├── Movie Plot Analyzer- PPT.pptx        # Presentation on plot analysis
    ├── html/                                # Raw HTML plot files
    │   ├── Taxi Blues.html
    │   ├── Sing.html
    │   └── ... (more HTML files)
    └── xml/                                 # Output XML files with clustering
        ├── movie_0.xml ... movie_9.xml
        ├── name.clusters.xml                # Clustered character names
        ├── tvtropes.clusters.xml            # Clustered trope metadata
```

---

## 🛠️ How to Use

> This project currently focuses on analysis and transformation using pre-prepared datasets.

1. Inspect `html/` files for source data.
2. Analyze the XML outputs in the `xml/` directory.
3. Refer to `Individual Project Report.docx` for methodology.
4. Use the `.pptx` files for presentation or academic submission.

---

## Setup Instructions

### 1. Install spaCy and Download Model

pip install spacy
python -m spacy download en_core_web_sm
```

---

### 2. Run the NER Script

> Example: If you have a script for NER and XML generation

python ner_to_xml.py

---

### 3. Validate XML with XSD

movie_schema.xsd

---

### 4. Transform XML to HTML with XSLT

movie_to_html.xsl
> **Note:** Replace `your_stylesheet.xsl` and `your_output.xml` with your actual stylesheet and XML output.

---

### 5. View the HTML / Load into SQLite UI

Open the generated HTML files directly in your browser or load them into your SQLite database if you have a Flask UI set up.

python app.py

Then open your browser and go to:  
`http://127.0.0.1:5000`

---

## 🔍 Use Cases

- Academic research on storytelling structures
- Film studies and trope detection
- Content generation systems for narratives
- Tools for creative writers seeking structural insights

---

## 📘 References

- Dataset: CMU Movie Summary Corpus
- spaCy: https://spacy.io
- XML/XSD: https://www.w3.org/XML/Schema/
- XSLT: https://www.w3.org/TR/xslt/
- SQLite: https://www.sqlite.org/
- Flask: https://flask.palletsprojects.com

---

## 🧠 Authors

- Abriti Chakraborty  
- Anushree Rege
- Rahul Bane

---

## 🏁 Future Improvements

- Build a web-based viewer to explore XML outputs
- Integrate NLP libraries (e.g., spaCy) for automated extraction
- Apply graph clustering for character/trope visualization
- Add REST API for querying plots and themes
