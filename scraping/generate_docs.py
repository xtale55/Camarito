"""
Generates the final PDF + DOCX from scraped data + authored synthesis text.
Open-source stack: python-docx + fpdf2 (no external binaries needed).
"""
import json
import re
from pathlib import Path
from datetime import date
from fpdf import FPDF
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = Path("/home/user/Camarito/scraping/output")
DATA = json.loads((OUT / "scraped_data.json").read_text(encoding="utf-8")) if (OUT / "scraped_data.json").exists() else {}

# Authored synthesis content (will be imported from content.py)
from content import CONTENT, REFERENCES_INTRO


def clean_text(s):
    if not s:
        return ""
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s)
    # Replace problematic chars for PDF latin-1 fallback
    return s.strip()


def build_references():
    """Aggregate all scraped records into a deduplicated reference list."""
    seen = set()
    refs = []
    for topic, items in DATA.items():
        for it in items:
            doi = (it.get("doi") or "").lower()
            title = clean_text(it.get("title", ""))[:200]
            if not title or len(title) < 15:
                continue
            key = doi or title.lower()[:80]
            if key in seen:
                continue
            seen.add(key)
            authors = it.get("authors", [])
            if isinstance(authors, list):
                au_str = ", ".join(authors[:5])
                if len(authors) > 5:
                    au_str += " et al."
            else:
                au_str = str(authors)
            year = it.get("year", "") or "s.d."
            journal = clean_text(it.get("journal", "") or it.get("publisher", ""))
            ref = f"{au_str} ({year}). {title}. {journal}."
            if doi:
                ref += f" DOI: {doi}"
            refs.append((au_str.split(",")[0] if au_str else "ZZZ", ref))
    refs.sort(key=lambda x: x[0].lower())
    return [r[1] for r in refs]


# ============================================================
# DOCX generation
# ============================================================
def gen_docx(out_path):
    doc = Document()

    # Default style
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    # Page margins
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # Cover page
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("QUALIDADE DE ÁGUA NA CARCINICULTURA")
    run.bold = True
    run.font.size = Pt(26)

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.add_run("\n\nCompêndio Técnico-Científico sobre o\nCultivo de Camarão Marinho").italic = True
    sub.runs[0].font.size = Pt(16)

    doc.add_paragraph("\n" * 4)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(
        "Síntese baseada em literatura científica internacional\n"
        "Fontes: Europe PMC · PubMed/NCBI · Crossref · DOAJ · FAO · Embrapa\n"
        "Idiomas pesquisados: Português e Inglês"
    ).font.size = Pt(12)

    doc.add_paragraph("\n" * 6)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(f"\n\n{date.today().strftime('%B de %Y')}").font.size = Pt(11)
    doc.add_page_break()

    # Table of contents (manual)
    doc.add_heading("SUMÁRIO", level=1)
    toc_items = [
        "APRESENTAÇÃO",
        "1. INTRODUÇÃO À CARCINICULTURA E A IMPORTÂNCIA DA QUALIDADE DE ÁGUA",
        "2. PARÂMETROS FÍSICO-QUÍMICOS DA ÁGUA",
        "  2.1 Oxigênio Dissolvido",
        "  2.2 pH e Alcalinidade",
        "  2.3 Temperatura",
        "  2.4 Salinidade",
        "  2.5 Transparência e Turbidez",
        "3. COMPOSTOS NITROGENADOS E SUBSTÂNCIAS TÓXICAS",
        "  3.1 Amônia (NH3 / NH4+)",
        "  3.2 Nitrito (NO2-)",
        "  3.3 Nitrato (NO3-)",
        "  3.4 Sulfeto de Hidrogênio (H2S)",
        "4. SISTEMAS DE CULTIVO E TRATAMENTO DA ÁGUA",
        "  4.1 Sistema de Bioflocos (BFT)",
        "  4.2 Sistemas de Recirculação (RAS)",
        "  4.3 Viveiros Tradicionais e Semi-Intensivos",
        "  4.4 Probióticos e Bioremediação",
        "  4.5 Aeração e Movimentação da Água",
        "5. DOENÇAS RELACIONADAS À QUALIDADE DE ÁGUA",
        "  5.1 WSSV - Vírus da Mancha Branca",
        "  5.2 AHPND / EMS - Vibrio parahaemolyticus",
        "  5.3 EHP - Enterocytozoon hepatopenaei",
        "  5.4 Vibrioses em Geral",
        "6. MONITORAMENTO, BIOSSEGURANÇA E BOAS PRÁTICAS",
        "7. CONSIDERAÇÕES FINAIS",
        "REFERÊNCIAS BIBLIOGRÁFICAS",
        "APÊNDICE A - SÍNTESE DOS ARTIGOS COLETADOS POR TÓPICO",
    ]
    for t in toc_items:
        p = doc.add_paragraph(t)
        p.paragraph_format.space_after = Pt(2)
    doc.add_page_break()

    # Write authored content
    for chapter in CONTENT:
        if chapter["level"] == 1:
            doc.add_heading(chapter["title"], level=1)
        elif chapter["level"] == 2:
            doc.add_heading(chapter["title"], level=2)
        elif chapter["level"] == 3:
            doc.add_heading(chapter["title"], level=3)

        for para in chapter["paragraphs"]:
            p = doc.add_paragraph(para)
            p.paragraph_format.first_line_indent = Cm(1.25)
            p.paragraph_format.space_after = Pt(6)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        if chapter.get("page_break"):
            doc.add_page_break()

    # References section
    doc.add_page_break()
    doc.add_heading("REFERÊNCIAS BIBLIOGRÁFICAS", level=1)
    doc.add_paragraph(REFERENCES_INTRO).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    refs = build_references()
    for i, r in enumerate(refs, 1):
        p = doc.add_paragraph(f"[{i}] {r}")
        p.paragraph_format.space_after = Pt(3)
        for run in p.runs:
            run.font.size = Pt(10)

    # Appendix A: scraped articles per topic
    doc.add_page_break()
    doc.add_heading("APÊNDICE A — SÍNTESE DOS ARTIGOS COLETADOS", level=1)
    doc.add_paragraph(
        "Esta seção apresenta os resumos (abstracts) e dados bibliográficos dos artigos científicos "
        "recuperados via scraping automatizado nas bases Europe PMC, PubMed, Crossref e DOAJ. "
        "Os artigos estão organizados por tópico de pesquisa."
    )

    topic_names = {
        "physicochemical": "A.1 Parâmetros físico-químicos",
        "nitrogen": "A.2 Compostos nitrogenados e tóxicos",
        "systems": "A.3 Sistemas de cultivo e tratamento",
        "diseases": "A.4 Doenças e qualidade de água",
    }

    for topic, items in DATA.items():
        doc.add_heading(topic_names.get(topic, topic), level=2)
        seen = set()
        kept = []
        for it in items:
            key = (it.get("doi", "").lower() or it.get("title", "")[:80].lower())
            if key and key not in seen:
                seen.add(key)
                kept.append(it)
        for j, it in enumerate(kept[:40], 1):
            title = clean_text(it.get("title", ""))
            if not title:
                continue
            ph = doc.add_paragraph()
            ph.add_run(f"A.{topic[0].upper()}.{j} {title}").bold = True
            meta = f"Fonte: {it.get('source','')} | Periódico: {clean_text(it.get('journal',''))} | Ano: {it.get('year','')}"
            if it.get("doi"):
                meta += f" | DOI: {it['doi']}"
            mp = doc.add_paragraph(meta)
            for r in mp.runs:
                r.font.size = Pt(9)
                r.italic = True
            ab = clean_text(it.get("abstract", ""))
            if ab:
                ap = doc.add_paragraph(ab[:2500])
                for r in ap.runs:
                    r.font.size = Pt(10)
                ap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.save(out_path)
    print(f"✓ DOCX saved: {out_path}")


# ============================================================
# PDF generation (fpdf2 with UTF-8 via DejaVu fallback)
# ============================================================
class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, "Qualidade de Água na Carcinicultura", align="C")
        self.ln(10)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Página {self.page_no() - 1}", align="C")


def safe_pdf_text(s):
    """fpdf2 with core fonts only supports latin-1. Strip/replace unsupported chars."""
    if not s:
        return ""
    repl = {
        "–": "-", "—": "-", "‘": "'", "’": "'",
        "“": '"', "”": '"', "•": "*", "…": "...",
        "°": " graus", "±": "+/-", "µ": "u", "α": "alfa",
        "β": "beta", "γ": "gama", "×": "x",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    return s.encode("latin-1", "replace").decode("latin-1")


def gen_pdf(out_path):
    pdf = PDF(format="A4")
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(20, 20, 20)
    # A4 page width = 210mm; usable width = 210 - 2*20 = 170mm
    W = 170

    # Cover
    pdf.add_page()
    pdf.set_y(60)
    pdf.set_font("Helvetica", "B", 24)
    pdf.multi_cell(W, 12, safe_pdf_text("QUALIDADE DE ÁGUA\nNA CARCINICULTURA"), align="C")
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 14)
    pdf.multi_cell(W, 8, safe_pdf_text("Compêndio Técnico-Científico sobre o\nCultivo de Camarão Marinho"), align="C")
    pdf.ln(30)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(W, 7, safe_pdf_text(
        "Síntese baseada em literatura científica internacional\n"
        "Fontes: Europe PMC, PubMed/NCBI, Crossref, DOAJ, FAO, Embrapa\n"
        "Idiomas pesquisados: Português e Inglês\n\n"
        f"{date.today().strftime('%B de %Y')}"
    ), align="C")

    # TOC
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(W, 10, "SUMÁRIO", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_font("Helvetica", "", 11)
    toc_items = [
        "APRESENTAÇÃO",
        "1. INTRODUÇÃO À CARCINICULTURA E A IMPORTÂNCIA DA QUALIDADE DE ÁGUA",
        "2. PARÂMETROS FÍSICO-QUÍMICOS DA ÁGUA",
        "    2.1 Oxigênio Dissolvido",
        "    2.2 pH e Alcalinidade",
        "    2.3 Temperatura",
        "    2.4 Salinidade",
        "    2.5 Transparência e Turbidez",
        "3. COMPOSTOS NITROGENADOS E SUBSTÂNCIAS TÓXICAS",
        "    3.1 Amônia",
        "    3.2 Nitrito",
        "    3.3 Nitrato",
        "    3.4 Sulfeto de Hidrogênio",
        "4. SISTEMAS DE CULTIVO E TRATAMENTO DA ÁGUA",
        "    4.1 Sistema de Bioflocos (BFT)",
        "    4.2 Sistemas de Recirculação (RAS)",
        "    4.3 Viveiros Tradicionais e Semi-Intensivos",
        "    4.4 Probióticos e Bioremediação",
        "    4.5 Aeração e Movimentação da Água",
        "5. DOENÇAS RELACIONADAS À QUALIDADE DE ÁGUA",
        "    5.1 WSSV - Vírus da Mancha Branca",
        "    5.2 AHPND / EMS",
        "    5.3 EHP",
        "    5.4 Vibrioses",
        "6. MONITORAMENTO, BIOSSEGURANÇA E BOAS PRÁTICAS",
        "7. CONSIDERAÇÕES FINAIS",
        "REFERÊNCIAS BIBLIOGRÁFICAS",
        "APÊNDICE A - SÍNTESE DOS ARTIGOS COLETADOS",
    ]
    for t in toc_items:
        pdf.multi_cell(W, 6, safe_pdf_text(t))

    # Authored content
    for chapter in CONTENT:
        if chapter.get("page_break_before"):
            pdf.add_page()

        if chapter["level"] == 1:
            pdf.ln(4)
            pdf.set_font("Helvetica", "B", 17)
            pdf.multi_cell(W, 9, safe_pdf_text(chapter["title"]))
            pdf.ln(3)
        elif chapter["level"] == 2:
            pdf.ln(3)
            pdf.set_font("Helvetica", "B", 13)
            pdf.multi_cell(W, 7, safe_pdf_text(chapter["title"]))
            pdf.ln(2)
        elif chapter["level"] == 3:
            pdf.ln(2)
            pdf.set_font("Helvetica", "B", 11)
            pdf.multi_cell(W, 6, safe_pdf_text(chapter["title"]))
            pdf.ln(1)

        pdf.set_font("Helvetica", "", 11)
        for para in chapter["paragraphs"]:
            pdf.multi_cell(W, 6, safe_pdf_text(para))
            pdf.ln(2)

        if chapter.get("page_break"):
            pdf.add_page()

    # References
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 17)
    pdf.cell(W, 10, "REFERÊNCIAS BIBLIOGRÁFICAS", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(W, 5, safe_pdf_text(REFERENCES_INTRO))
    pdf.ln(3)
    refs = build_references()
    for i, r in enumerate(refs, 1):
        pdf.multi_cell(W, 5, safe_pdf_text(f"[{i}] {r}"))
        pdf.ln(1)

    # Appendix
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 17)
    pdf.cell(W, 10, "APÊNDICE A - SÍNTESE DOS ARTIGOS", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(W, 5, safe_pdf_text(
        "Resumos e dados bibliográficos dos artigos científicos recuperados via scraping automatizado "
        "nas bases Europe PMC, PubMed, Crossref e DOAJ, organizados por tópico de pesquisa."
    ))

    topic_names = {
        "physicochemical": "A.1 Parâmetros físico-químicos",
        "nitrogen": "A.2 Compostos nitrogenados e tóxicos",
        "systems": "A.3 Sistemas de cultivo e tratamento",
        "diseases": "A.4 Doenças e qualidade de água",
    }
    for topic, items in DATA.items():
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 13)
        pdf.multi_cell(W, 7, safe_pdf_text(topic_names.get(topic, topic)))
        pdf.ln(1)
        seen = set()
        kept = []
        for it in items:
            key = (it.get("doi", "").lower() or it.get("title", "")[:80].lower())
            if key and key not in seen:
                seen.add(key)
                kept.append(it)
        for j, it in enumerate(kept[:40], 1):
            title = clean_text(it.get("title", ""))
            if not title:
                continue
            pdf.set_font("Helvetica", "B", 10)
            pdf.multi_cell(W, 5, safe_pdf_text(f"A.{j} {title}"))
            pdf.set_font("Helvetica", "I", 9)
            meta = f"Fonte: {it.get('source','')} | Periódico: {clean_text(it.get('journal',''))} | Ano: {it.get('year','')}"
            if it.get("doi"):
                meta += f" | DOI: {it['doi']}"
            pdf.multi_cell(W, 4, safe_pdf_text(meta))
            ab = clean_text(it.get("abstract", ""))
            if ab:
                pdf.set_font("Helvetica", "", 10)
                pdf.multi_cell(W, 5, safe_pdf_text(ab[:2200]))
            pdf.ln(2)

    pdf.output(out_path)
    print(f"✓ PDF saved: {out_path}")


if __name__ == "__main__":
    pdf_path = OUT / "Qualidade_Agua_Carcinicultura.pdf"
    docx_path = OUT / "Qualidade_Agua_Carcinicultura.docx"
    gen_docx(docx_path)
    gen_pdf(pdf_path)
    print("\n✓ All documents generated.")
