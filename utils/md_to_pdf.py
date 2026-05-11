#!/usr/bin/env python3
"""
Convert Markdown to PDF using ReportLab.
Simple converter that handles basic markdown elements.
"""

import re
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors


def parse_markdown_to_pdf(md_file, pdf_file):
    """Convert markdown file to PDF."""

    # Read markdown
    with open(md_file, 'r') as f:
        content = f.read()

    # Create PDF
    doc = SimpleDocTemplate(
        str(pdf_file),
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch,
    )

    # Styles
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    h1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#0066cc'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )

    h2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#0066cc'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )

    h3_style = ParagraphStyle(
        'CustomH3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#333333'),
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6,
        alignment=TA_LEFT
    )

    code_style = ParagraphStyle(
        'CustomCode',
        parent=styles['Code'],
        fontSize=9,
        textColor=colors.HexColor('#d63384'),
        fontName='Courier',
        leftIndent=20,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['BodyText'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        leftIndent=20,
        spaceAfter=4
    )

    # Story
    story = []

    # Split content into lines
    lines = content.split('\n')

    in_code_block = False
    code_block_lines = []
    in_list = False

    for line in lines:
        # Skip empty lines in code blocks
        if in_code_block:
            if line.strip().startswith('```'):
                in_code_block = False
                # Add code block
                code_text = '\n'.join(code_block_lines)
                code_text = code_text.replace('<', '&lt;').replace('>', '&gt;')
                story.append(Paragraph(f'<font name="Courier" size="8">{code_text}</font>', code_style))
                story.append(Spacer(1, 0.1*inch))
                code_block_lines = []
            else:
                code_block_lines.append(line)
            continue

        # Code blocks
        if line.strip().startswith('```'):
            in_code_block = True
            continue

        # Skip empty lines
        if not line.strip():
            if in_list:
                in_list = False
                story.append(Spacer(1, 0.1*inch))
            continue

        # Headers
        if line.startswith('# '):
            text = line[2:].strip()
            # First H1 is title
            if len(story) == 0:
                story.append(Paragraph(text, title_style))
                story.append(Spacer(1, 0.2*inch))
            else:
                story.append(PageBreak())
                story.append(Paragraph(text, h1_style))
                story.append(Spacer(1, 0.15*inch))

        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, h2_style))
            story.append(Spacer(1, 0.1*inch))

        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, h3_style))

        elif line.startswith('#### '):
            text = line[5:].strip()
            story.append(Paragraph(f'<b>{text}</b>', body_style))

        # Bullet lists
        elif line.strip().startswith('- ') or line.strip().startswith('* '):
            in_list = True
            text = line.strip()[2:].strip()
            # Handle bold
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'__(.*?)__', r'<b>\1</b>', text)
            # Handle italic
            text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
            text = re.sub(r'_(.*?)_', r'<i>\1</i>', text)
            # Handle inline code
            text = re.sub(r'`(.*?)`', r'<font name="Courier" color="#d63384">\1</font>', text)

            story.append(Paragraph(f'• {text}', bullet_style))

        # Numbered lists
        elif re.match(r'^\d+\.\s', line.strip()):
            in_list = True
            text = re.sub(r'^\d+\.\s', '', line.strip())
            # Handle formatting
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
            text = re.sub(r'`(.*?)`', r'<font name="Courier" color="#d63384">\1</font>', text)

            number = re.match(r'^(\d+)\.', line.strip()).group(1)
            story.append(Paragraph(f'{number}. {text}', bullet_style))

        # Regular paragraphs
        else:
            in_list = False
            text = line.strip()

            # Handle bold
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = re.sub(r'__(.*?)__', r'<b>\1</b>', text)

            # Handle italic
            text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
            text = re.sub(r'_(.*?)_', r'<i>\1</i>', text)

            # Handle inline code
            text = re.sub(r'`(.*?)`', r'<font name="Courier" color="#d63384">\1</font>', text)

            # Handle links
            text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<link href="\2" color="blue">\1</link>', text)

            if text:
                story.append(Paragraph(text, body_style))

    # Build PDF
    doc.build(story)
    print(f"✓ PDF created: {pdf_file}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: md_to_pdf.py <input.md> <output.pdf>")
        sys.exit(1)

    md_file = Path(sys.argv[1])
    pdf_file = Path(sys.argv[2])

    if not md_file.exists():
        print(f"Error: {md_file} not found")
        sys.exit(1)

    parse_markdown_to_pdf(md_file, pdf_file)
