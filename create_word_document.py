"""
Script to create Word document from course materials
سكريبت لإنشاء ملف Word من مواد الدورة
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import os
import re

def clean_markdown(text):
    """Remove markdown formatting for cleaner Word output"""
    # Remove code blocks
    text = re.sub(r'```[\s\S]*?```', '', text)
    # Remove inline code
    text = re.sub(r'`([^`]+)`', r'\1', text)
    # Remove bold
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    # Remove italic
    text = re.sub(r'\*([^*]+)\*', r'\1', text)
    # Remove links but keep text
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    return text

def add_markdown_content(doc, content):
    """Add markdown content to Word document with basic formatting"""
    lines = content.split('\n')
    
    in_table = False
    table_data = []
    
    for line in lines:
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            continue
        
        # Skip ASCII art boxes (lines with only special characters)
        if all(c in '┌┐└┘│─├┤┬┴┼═║╔╗╚╝╠╣╦╩╬▼▲►◄●○□■▪▫★☆✓✗✅❌⚠️🔧📷💳🧠🤖📱💰🏥🚗' for c in stripped.replace(' ', '')):
            continue
            
        # Detect table rows
        if stripped.startswith('|') and stripped.endswith('|'):
            if '---' in stripped:
                continue  # Skip separator rows
            in_table = True
            cells = [cell.strip() for cell in stripped.split('|')[1:-1]]
            table_data.append(cells)
            continue
        elif in_table:
            # End of table, add it to document
            if table_data:
                try:
                    num_cols = max(len(row) for row in table_data)
                    table = doc.add_table(rows=len(table_data), cols=num_cols)
                    table.style = 'Table Grid'
                    for i, row_data in enumerate(table_data):
                        row = table.rows[i]
                        for j, cell_text in enumerate(row_data):
                            if j < len(row.cells):
                                row.cells[j].text = clean_markdown(cell_text)
                except:
                    pass
                table_data = []
            in_table = False
        
        # Headers
        if stripped.startswith('# '):
            heading = doc.add_heading(clean_markdown(stripped[2:]), level=1)
            heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif stripped.startswith('## '):
            doc.add_heading(clean_markdown(stripped[3:]), level=2)
        elif stripped.startswith('### '):
            doc.add_heading(clean_markdown(stripped[4:]), level=3)
        elif stripped.startswith('#### '):
            doc.add_heading(clean_markdown(stripped[5:]), level=4)
        # Bullet points
        elif stripped.startswith('- ') or stripped.startswith('* '):
            p = doc.add_paragraph(clean_markdown(stripped[2:]), style='List Bullet')
        elif re.match(r'^\d+\. ', stripped):
            text = re.sub(r'^\d+\. ', '', stripped)
            p = doc.add_paragraph(clean_markdown(text), style='List Number')
        # Regular paragraphs (skip lines that look like ASCII art)
        elif not all(c in '┌┐└┘│─├┤┬┴┼═║╔╗╚╝╠╣╦╩╬│ \t' for c in stripped):
            if len(stripped) > 3:  # Skip very short lines
                p = doc.add_paragraph(clean_markdown(stripped))

def main():
    # Create document
    doc = Document()
    
    # Set document title
    title = doc.add_heading('تطبيقات الذكاء الاصطناعي', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Applications of Artificial Intelligence')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('مواد الدورة الدراسية - 16 أسبوع')
    doc.add_page_break()
    
    # List of week files in order
    week_files = [
        ('Week_01_Introduction_to_Networking.md', 'Week 1: Introduction to Networking'),
        ('Week_02_Types_of_Networks.md', 'Week 2: Types of Networks'),
        ('Week_03_Network_Threats_Security.md', 'Week 3: Network Threats and Security'),
        ('Week_04_ECommerce_Electronic_Banking.md', 'Week 4: E-Commerce and Electronic Banking'),
        ('Week_05_ATM_Mobile_Banking.md', 'Week 5: ATM and Mobile Banking'),
        ('Week_06_Computer_Troubleshooting.md', 'Week 6: Computer Troubleshooting'),
        ('Week_08_Introduction_to_AI.md', 'Week 8: Introduction to AI'),
        ('Week_09_AI_Techniques_Approaches.md', 'Week 9: AI Techniques and Approaches'),
        ('Week_10_AI_Daily_Life.md', 'Week 10: AI in Daily Life'),
        ('Week_11_AI_Healthcare_Finance_Transport.md', 'Week 11: AI in Healthcare, Finance, and Transportation'),
    ]
    
    # Add table of contents
    doc.add_heading('Table of Contents | فهرس المحتويات', level=1)
    for filename, title in week_files:
        doc.add_paragraph(title, style='List Number')
    
    doc.add_paragraph('Week 7: Mid-Term Exam | الأسبوع 7: الامتحان النصفي')
    doc.add_paragraph('Week 15-16: Final Exam | الأسبوع 15-16: الامتحان النهائي')
    
    doc.add_page_break()
    
    # Add content from each week file
    course_dir = r'c:\Users\HP EliteBook\Desktop\2nd-pr\AI_Course'
    
    for filename, week_title in week_files:
        filepath = os.path.join(course_dir, filename)
        
        if os.path.exists(filepath):
            print(f'Processing: {filename}')
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Add page break before each week
            doc.add_page_break()
            
            # Add content
            add_markdown_content(doc, content)
        else:
            print(f'File not found: {filepath}')
    
    # Save document
    output_path = r'c:\Users\HP EliteBook\Desktop\2nd-pr\AI_Course_Materials.docx'
    doc.save(output_path)
    print(f'\n✅ Document saved successfully to: {output_path}')
    print('تم حفظ الملف بنجاح!')

if __name__ == '__main__':
    main()
