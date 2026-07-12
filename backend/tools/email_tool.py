import os

OUTPUT_DIR = "output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "newsletter.html")


def save_newsletter(newsletter):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    template = f"""
<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<title>Weekly AI Newsletter</title>

<style>

*{{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Segoe UI,Arial,sans-serif;
}}

body{{
background:#eef3f8;
padding:40px;
}}

.container{{
max-width:900px;
margin:auto;
background:white;
border-radius:15px;
overflow:hidden;
box-shadow:0 10px 30px rgba(0,0,0,.12);
}}

.header{{
background:#2563eb;
color:white;
padding:30px;
text-align:center;
}}

.header h1{{
font-size:38px;
}}

.header p{{
margin-top:10px;
}}

.content{{
padding:35px;
line-height:1.8;
font-size:17px;
color:#333;
}}

.footer{{
padding:20px;
text-align:center;
background:#f8fafc;
color:#666;
}}

</style>

</head>

<body>

<div class="container">

<div class="header">
<h1>🤖 Weekly AI Newsletter</h1>
<p>Generated using LangGraph + Gemini + NewsAPI</p>
</div>

<div class="content">

{{NEWSLETTER}}

</div>

<div class="footer">
Generated automatically by AI Newsletter Agent
</div>

</div>

</body>

</html>
"""

    html = template.replace(
        "{{NEWSLETTER}}",
        newsletter.replace("\n", "<br>")
    )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(html)

    print(f"\nNewsletter saved to: {OUTPUT_FILE}")


if __name__ == "__main__":

    sample = """
# Weekly AI Newsletter

## Introduction

This week's AI news was packed with exciting developments.

### OpenAI

Released a new model.

Why it matters:
AI is evolving rapidly.

Thanks for reading!
"""

    save_newsletter(sample)