"""
دمج درجات جميع المواد وحساب المعدل النهائي
Merge all subject grades and calculate final average
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows

# File paths
files = {
    'حقوق انسان': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\ حقوق انسان- ذكاء اصطناعي صباحي - درجات _.xlsx',
    'اسس برمجة': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\اسس برمجة - ذكاء اصطناعي صباحي - درجات _.xlsx',
    'الاحصاء': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\الاحصاء - ذكاء اصطناعي صباحي - درجات _.xlsx',
    'الرياضيات': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\الرياضيات - ذكاء اصطناعي صباحي - درجات _.xlsx',
    'المعامل': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\المعامل - ذكاء اصطناعي صباحي - درجات _.xlsx',
    'مبادئ ذكاء اصطناعي': r'c:\Users\HPELIT~1\AppData\Local\Temp\360zip$Temp\360$3\مبادئ ذكاء اصطناعي - ذكاء اصطناعي صباحي - درجات _.xlsx'
}

# Read all files and extract final grades
all_grades = {}

for subject_name, file_path in files.items():
    try:
        # Read Excel skipping header rows - data starts from row 4 (index 3)
        df = pd.read_excel(file_path, header=2)  # Row 3 has the column headers
        print(f"\n=== {subject_name} ===")
        print(f"Columns: {df.columns.tolist()}")
        print(f"First rows:\n{df.head()}")
        
        # The structure is: ت (index), الاسم الرباعي (name), الدرجة النهائية 100% (grade)
        # Find columns by position or name
        name_col = None
        grade_col = None
        
        for col in df.columns:
            col_str = str(col)
            if 'الاسم' in col_str or 'الرباعي' in col_str:
                name_col = col
            if 'الدرجة' in col_str or '100%' in col_str or 'النهائية' in col_str:
                grade_col = col
        
        # If not found by name, use position (usually column 1 is name, column 2 is grade)
        if name_col is None and len(df.columns) >= 2:
            name_col = df.columns[1]
        if grade_col is None and len(df.columns) >= 3:
            grade_col = df.columns[2]
        
        print(f"Name column: {name_col}")
        print(f"Grade column: {grade_col}")
        
        if name_col and grade_col:
            for idx, row in df.iterrows():
                name = row[name_col]
                if pd.notna(name) and str(name).strip() and not str(name).startswith('Unnamed'):
                    name = str(name).strip()
                    grade = row[grade_col]
                    if pd.notna(grade):
                        try:
                            grade = float(grade)
                            if name not in all_grades:
                                all_grades[name] = {}
                            # Grade is already out of 100
                            all_grades[name][subject_name] = grade
                        except:
                            pass
                            
    except Exception as e:
        print(f"Error reading {subject_name}: {e}")
        import traceback
        traceback.print_exc()

print("\n\n=== Processing Results ===")
print(f"Total students found: {len(all_grades)}")

# Create result DataFrame
results = []
for student_name, grades in all_grades.items():
    row = {'اسم الطالب': student_name}
    total = 0
    count = 0
    passed_subjects = 0
    
    for subject in files.keys():
        grade = grades.get(subject, 0)
        row[subject] = grade
        total += grade
        count += 1
        if grade >= 50:  # Pass threshold is 50%
            passed_subjects += 1
    
    if count > 0:
        row['المعدل العام'] = round(total / count, 2)
        row['نسبة النجاح'] = round((passed_subjects / count) * 100, 2)
        row['عدد المواد الناجحة'] = passed_subjects
        row['عدد المواد الراسبة'] = count - passed_subjects
    
    results.append(row)

# Create DataFrame and sort by average descending
df_results = pd.DataFrame(results)
df_results = df_results.sort_values(by='المعدل العام', ascending=False)
df_results.insert(0, 'الترتيب', range(1, len(df_results) + 1))

# Save to Excel with formatting
output_path = r'c:\Users\HP EliteBook\Desktop\2nd-pr\Student_Rankings.xlsx'

# Create workbook
wb = Workbook()
ws = wb.active
ws.title = "ترتيب الطلاب"

# Define styles
header_font = Font(name='Arial', size=12, bold=True, color='FFFFFF')
header_fill = PatternFill(start_color='2E75B6', end_color='2E75B6', fill_type='solid')
header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

data_font = Font(name='Arial', size=11)
data_alignment = Alignment(horizontal='center', vertical='center')

thin_border = Border(
    left=Side(style='thin', color='000000'),
    right=Side(style='thin', color='000000'),
    top=Side(style='thin', color='000000'),
    bottom=Side(style='thin', color='000000')
)

pass_fill = PatternFill(start_color='98D8AA', end_color='98D8AA', fill_type='solid')
fail_fill = PatternFill(start_color='FF6B6B', end_color='FF6B6B', fill_type='solid')
warning_fill = PatternFill(start_color='FFD93D', end_color='FFD93D', fill_type='solid')

# Write data
for r_idx, row in enumerate(dataframe_to_rows(df_results, index=False, header=True), 1):
    for c_idx, value in enumerate(row, 1):
        cell = ws.cell(row=r_idx, column=c_idx, value=value)
        cell.border = thin_border
        cell.alignment = data_alignment
        
        if r_idx == 1:  # Header row
            cell.font = header_font
            cell.fill = header_fill
        else:
            cell.font = data_font
            # Color based on grade (for subject columns)
            if c_idx >= 3 and c_idx <= 8:  # Subject grade columns
                try:
                    if float(value) < 50:
                        cell.fill = fail_fill
                    elif float(value) < 60:
                        cell.fill = warning_fill
                    else:
                        cell.fill = pass_fill
                except:
                    pass
            # Color for average
            if c_idx == 9:  # Average column
                try:
                    if float(value) < 50:
                        cell.fill = fail_fill
                    elif float(value) < 60:
                        cell.fill = warning_fill
                    else:
                        cell.fill = pass_fill
                except:
                    pass

# Adjust column widths
ws.column_dimensions['A'].width = 8
ws.column_dimensions['B'].width = 30
for col in ['C', 'D', 'E', 'F', 'G', 'H']:
    ws.column_dimensions[col].width = 15
ws.column_dimensions['I'].width = 12
ws.column_dimensions['J'].width = 12
ws.column_dimensions['K'].width = 15
ws.column_dimensions['L'].width = 15

# Add summary statistics
summary_row = len(df_results) + 4
ws.cell(row=summary_row, column=1, value="إحصائيات عامة").font = Font(bold=True, size=14)

stats = [
    ('إجمالي عدد الطلاب', len(df_results)),
    ('أعلى معدل', df_results['المعدل العام'].max()),
    ('أدنى معدل', df_results['المعدل العام'].min()),
    ('متوسط المعدلات', round(df_results['المعدل العام'].mean(), 2)),
    ('عدد الطلاب الناجحين (معدل >= 50)', len(df_results[df_results['المعدل العام'] >= 50])),
    ('نسبة النجاح الكلية', f"{round(len(df_results[df_results['المعدل العام'] >= 50]) / len(df_results) * 100, 2)}%"),
]

for i, (label, value) in enumerate(stats):
    ws.cell(row=summary_row + 1 + i, column=1, value=label).font = Font(bold=True)
    ws.cell(row=summary_row + 1 + i, column=2, value=value)

# Subject statistics
sub_stats_row = summary_row + len(stats) + 3
ws.cell(row=sub_stats_row, column=1, value="إحصائيات المواد").font = Font(bold=True, size=14)

subjects = list(files.keys())
ws.cell(row=sub_stats_row + 1, column=1, value="المادة").font = Font(bold=True)
ws.cell(row=sub_stats_row + 1, column=2, value="المعدل").font = Font(bold=True)
ws.cell(row=sub_stats_row + 1, column=3, value="نسبة النجاح").font = Font(bold=True)

for i, subject in enumerate(subjects):
    if subject in df_results.columns:
        avg = round(df_results[subject].mean(), 2)
        pass_rate = round(len(df_results[df_results[subject] >= 50]) / len(df_results) * 100, 2)
        
        ws.cell(row=sub_stats_row + 2 + i, column=1, value=subject)
        ws.cell(row=sub_stats_row + 2 + i, column=2, value=avg)
        ws.cell(row=sub_stats_row + 2 + i, column=3, value=f"{pass_rate}%")

wb.save(output_path)
print(f"\n✅ تم حفظ النتائج في: {output_path}")
print(f"\nأعلى 5 طلاب:")
print(df_results[['الترتيب', 'اسم الطالب', 'المعدل العام', 'نسبة النجاح']].head().to_string(index=False))
