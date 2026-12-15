"""Generate the USNCCM19 Jekyll data from the downloadable Word outline."""

import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "assets/usnccm19/course-plan.docx"
OUTPUT = ROOT / "_data/usnccm19_plan.json"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
HEADING = re.compile(r"Lecture\s*[-–—]?\s*(\d+)\s*:\s*(.+)", re.I)
URL = re.compile(r'https?://[^\s<>"\u201d]+', re.I)

# Keep labels compact. The document determines which papers appear and in what order.
LABELS = {
    "2108.07258": "Foundation models",
    "language_models_are_unsupervised_multitask_learners.pdf": "GPT-2",
    "2001.08361": "Scaling laws",
    "3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf": "Attention Is All You Need",
    "2010.11929": "Vision Transformer",
    "2006.11239": "DDPM",
    "2210.02747": "Flow matching",
    "2509.21670": "MORPH",
    "2611.02031": "SensOFormer",
    "2405.19101": "Poseidon",
    "2403.03542": "DPOT",
    "2505.24717": "PDE-Transformer",
    "PDE-CARMA.pdf": "PDE-CARMA",
    "2509.02846": "Reward models",
    "2106.09685": "LoRA",
    "2603.15431": "Physics-informed fine-tuning",
    "2608.11937": "Distillation",
    "2610.15173": "Fluid flow control",
    "2506.22653": "URSA",
}

# Expand shorthand only when the wording in Word matches. New text passes through.
WEB_TEXT = {
    "Introduction to FMs": "Introduction to foundation models",
    "What are foundation models? Reasons to build them?": "What are foundation models and why build them?",
    "GPT-2 paper": "GPT-2",
    "Attention is all you need": "Self-attention",
    "ViT paper": "Vision transformers (ViT)",
    "Diffusion models: DDPM paper": "Denoising diffusion models (DDPM)",
    "Flow matching model": "Flow matching",
    "Pretraining - Physics Foundation models": "Pretraining physics foundation models",
    "MORPH foundation models for physical systems": "MORPH for physical systems",
    "SensOFormer foundation model for particle accelerators": "SensOFormer for particle accelerators",
    "Other FMs architectures: Poseidon, DPOT architecture, PDE-Transformer": "Poseidon, DPOT and PDE-Transformer architectures",
    "Time-time scaling: Reasoning with foundation models": "Test-time scaling and reasoning with foundation models",
    "Reasoning with foundation models through diffusion and flow matching models for PDE: PDE-CARMA paper": "Diffusion and flow matching for PDEs with PDE-CARMA",
    "Reasoning with deterministic operators using reward models": "Reward models for deterministic operators",
    "Post-training: Supervised finetuning": "Post-training with supervised fine-tuning",
    "SFT MORPH": "Fine-tuning MORPH",
    "extreme material dynamics like explosive dynamics and fracture mechanics": "Explosive dynamics and fracture mechanics",
    "structural health monitoring of composites": "Structural health monitoring of composites",
    "material properties estimation in composites": "Estimating composite material properties",
    "atmospheric flows reconstruction with limited sensors": "Reconstructing atmospheric flows from sparse sensors",
    "SFT SensOFormer for fault identification at CEBAF accelerators": "Fine-tuning SensOFormer for fault identification at CEBAF",
    "Physics-informed SFT": "Physics-informed fine-tuning",
    "Post-training: RL": "Post-training with reinforcement learning",
    "MORPH to control fluid flow": "Controlling fluid flow with MORPH",
    "Inverse design of materials for explosive dynamics using Agentic AI": "Inverse design of materials for explosive dynamics using agentic AI",
    "URSA introduction for scientific design": "Introduction to URSA for scientific design",
}


def paragraphs(path):
    """Read both visible URLs and named Word hyperlinks without opening any links."""
    with ZipFile(path) as doc:
        body = ET.fromstring(doc.read("word/document.xml")).find(W + "body")
        rels = ET.fromstring(doc.read("word/_rels/document.xml.rels"))
    targets = {rel.get("Id"): rel.get("Target") for rel in rels
               if rel.get("Type", "").endswith("/hyperlink")}

    def content(node):
        if node.tag == W + "t":
            return node.text or ""
        if node.tag in (W + "tab", W + "br"):
            return " "
        value = "".join(content(child) for child in node)
        if node.tag == W + "hyperlink" and not URL.search(value):
            target = targets.get(node.get(R + "id"), "")
            if URL.fullmatch(target):
                value += " " + target + " "
        return value

    for paragraph in body.iter(W + "p"):
        line = " ".join(content(paragraph).split())
        if line:
            yield line


def reading(url, topic):
    # The original plan repeats the flow matching URL for PDE-CARMA in Lecture 4.
    if "PDE-CARMA" in topic and url == "https://arxiv.org/pdf/2210.02747":
        url = "https://raw.githubusercontent.com/lanl/pde-carma/main/docs/assets/PDE-CARMA.pdf"
    if url == "https://arxiv.org/pdf/2509.21670":
        url += "v4"
    if url == "https://openreview.net/forum?id=K6EgBg6WvB":
        url = "https://arxiv.org/pdf/2506.22653"
    key = urlsplit(url).path.rsplit("/", 1)[-1]
    if urlsplit(url).hostname == "arxiv.org":
        key = re.sub(r"v\d+$", "", key)
    return {"label": LABELS.get(key, topic or key or urlsplit(url).hostname), "url": url}


def lectures(lines):
    rows = []
    for line in lines:
        heading = HEADING.fullmatch(line)
        if heading:
            number, title = heading.groups()
            if int(number) != len(rows) + 1:
                raise ValueError(f"Expected Lecture-{len(rows) + 1}, found {line}")
            title = title.rstrip(": ")
            rows.append({"title": WEB_TEXT.get(title, title), "topics": [], "readings": []})
            continue
        if not rows or re.match(r"Lecture\s*[-–—]?\s*\d", line, re.I):
            raise ValueError(f"Expected a 'Lecture-N: Title' heading, found {line!r}")

        row = rows[-1]
        links = [url.rstrip(".,;") for url in URL.findall(line)]
        text = re.sub(r"\s+,", ",", URL.sub("", line)).strip(" ,:")
        if text.lower() in ("slides", "colab") and links:
            row[text.lower()] = links[0]
            continue
        if text:
            row["topics"].append(WEB_TEXT.get(text, text))
        # Word sometimes puts the link on the next line after a bullet.
        topic = row["topics"][-1] if row["topics"] else ""
        row["readings"].extend(reading(url, topic) for url in links)
    if not rows:
        raise ValueError("No lecture headings found in the course plan")
    return rows


if __name__ == "__main__":
    plan = lectures(paragraphs(PLAN))
    OUTPUT.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {len(plan)} lectures and {sum(len(r['readings']) for r in plan)} reading links")
