# RankUp Academy 🎓

Coaching institute website demo by Shubhant Labs — courses, results and admissions.

**Live demo:** https://shubhantlabs.github.io/demo/coaching/

## 📁 Project Structure

```
index.html          ← page structure (HTML only)
css/style.css       ← design & colours
js/main.js          ← features & logic
js/products.js      ← data you edit (products / menu / courses)
images/             ← all photos, named by product
admin/              ← admin dashboard (own index.html, css/, js/)
README.md           ← this file
```

Code is formatted and commented so anyone can read and edit it.


## 🐍 Python Backend

Same human-readable structure in every Shubhant Labs project:

```
app/
├── models/       # One file per table
├── controllers/  # One file per resource
├── routes/       # web.py (pages) + api.py (JSON API)
└── services/
database/
├── schema.sql
└── seeders/
resources/views/
public assets: css/ js/ images/ admin/
run.py            # python run.py
requirements.txt
tests/
```

Run: `pip install -r requirements.txt` then `python run.py`
