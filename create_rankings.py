"""
إنشاء ترتيب الطلاب حسب المعدل العام
Create student rankings by overall average
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows

# بيانات الطلاب - جميع المواد من 100
students_data = {
    'كاظم محمد جاسم منشد': {'حقوق انسان': 68, 'مبادئ ذكاء اصطناعي': 82, 'اسس برمجة': 71, 'الاحصاء': 71, 'الرياضيات': 80, 'المعامل': 85},
    'ريتاج هيثم خلف يوسف': {'حقوق انسان': 56, 'مبادئ ذكاء اصطناعي': 75, 'اسس برمجة': 32, 'الاحصاء': 39, 'الرياضيات': 73, 'المعامل': 50},
    'يوسف ميثاق طالب عجيل': {'حقوق انسان': 64, 'مبادئ ذكاء اصطناعي': 76, 'اسس برمجة': 52, 'الاحصاء': 56, 'الرياضيات': 74, 'المعامل': 65},
    'حسين علي دوشان كاظم': {'حقوق انسان': 67, 'مبادئ ذكاء اصطناعي': 72, 'اسس برمجة': 56, 'الاحصاء': 60, 'الرياضيات': 62, 'المعامل': 68},
    'نورالحسن باسم عبدالرزاق حسين': {'حقوق انسان': 70, 'مبادئ ذكاء اصطناعي': 70, 'اسس برمجة': 71, 'الاحصاء': 70, 'الرياضيات': 81, 'المعامل': 79},
    'مصطفى فؤاد فاضل عبد الامير': {'حقوق انسان': 0, 'مبادئ ذكاء اصطناعي': 0, 'اسس برمجة': 28, 'الاحصاء': 0, 'الرياضيات': 30, 'المعامل': 0},
    'علي جمال خلف فعيل': {'حقوق انسان': 73, 'مبادئ ذكاء اصطناعي': 78, 'اسس برمجة': 53, 'الاحصاء': 53, 'الرياضيات': 71, 'المعامل': 58},
    'مصطفى محمد مردان حسن': {'حقوق انسان': 58, 'مبادئ ذكاء اصطناعي': 73, 'اسس برمجة': 55, 'الاحصاء': 59, 'الرياضيات': 70, 'المعامل': 50},
    'ضحى حيدر كمال جوده': {'حقوق انسان': 60, 'مبادئ ذكاء اصطناعي': 62, 'اسس برمجة': 50, 'الاحصاء': 60, 'الرياضيات': 71, 'المعامل': 60},
    'علي محمد جبار حسين': {'حقوق انسان': 60, 'مبادئ ذكاء اصطناعي': 76, 'اسس برمجة': 65, 'الاحصاء': 80, 'الرياضيات': 70, 'المعامل': 58},
    'بنين ديار رحيم صفر': {'حقوق انسان': 70, 'مبادئ ذكاء اصطناعي': 81, 'اسس برمجة': 57, 'الاحصاء': 71, 'الرياضيات': 80, 'المعامل': 63},
    'زهراء محمد سريح عبد الحسن': {'حقوق انسان': 60, 'مبادئ ذكاء اصطناعي': 84, 'اسس برمجة': 61, 'الاحصاء': 79, 'الرياضيات': 76, 'المعامل': 72},
    'زهراء ابراهيم مهدي خضير': {'حقوق انسان': 70, 'مبادئ ذكاء اصطناعي': 85, 'اسس برمجة': 65, 'الاحصاء': 71, 'الرياضيات': 74, 'المعامل': 71},
    'منتظر حميد عذاب ضاحي': {'حقوق انسان': 70, 'مبادئ ذكاء اصطناعي': 86, 'اسس برمجة': 67, 'الاحصاء': 88, 'الرياضيات': 75, 'المعامل': 73},
    'نبأ جاسم رحمه شايع': {'حقوق انسان': 74, 'مبادئ ذكاء اصطناعي': 75, 'اسس برمجة': 67, 'الاحصاء': 80, 'الرياضيات': 80, 'المعامل': 79},
    'معصومة عبد الحسين جبار عبدالله': {'حقوق انسان': 56, 'مبادئ ذكاء اصطناعي': 73, 'اسس برمجة': 61, 'الاحصاء': 73, 'الرياضيات': 78, 'المعامل': 76},
    'داليا كريم ليلو منصور': {'حقوق انسان': 65, 'مبادئ ذكاء اصطناعي': 82, 'اسس برمجة': 62, 'الاحصاء': 80, 'الرياضيات': 70, 'المعامل': 77},
    'سبأ محمد صبري سلطان': {'حقوق انسان': 60, 'مبادئ ذكاء اصطناعي': 90, 'اسس برمجة': 55, 'الاحصاء': 76, 'الرياضيات': 81, 'المعامل': 57},
    'رقيه اثير احمد مطلق': {'حقوق انسان': 56, 'مبادئ ذكاء اصطناعي': 85, 'اسس برمجة': 50, 'الاحصاء': 65, 'الرياضيات': 65, 'المعامل': 61},
}

# قائمة المواد
subjects = ['حقوق انسان', 'مبادئ ذكاء اصطناعي', 'اسس برمجة', 'الاحصاء', 'الرياضيات', 'المعامل']

# إنشاء DataFrame
results = []
for student_name, grades in students_data.items():
    row = {'اسم الطالب': student_name}
    total = 0
    passed_subjects = 0
    
    for subject in subjects:
        grade = grades.get(subject, 0)
        row[subject] = grade
        total += grade
        if grade >= 50:
            passed_subjects += 1
    
    row['المعدل العام'] = round(total / len(subjects), 2)
    row['نسبة النجاح'] = f"{round((passed_subjects / len(subjects)) * 100, 1)}%"
    row['المواد الناجحة'] = passed_subjects
    row['المواد الراسبة'] = len(subjects) - passed_subjects
    
    results.append(row)

# إنشاء DataFrame وترتيب تنازلياً
df = pd.DataFrame(results)
df = df.sort_values(by='المعدل العام', ascending=False)
df.insert(0, 'الترتيب', range(1, len(df) + 1))

# إنشاء ملف Excel
wb = Workbook()
ws = wb.active
ws.title = "ترتيب الطلاب"

# الأنماط
header_font = Font(name='Arial', size=11, bold=True, color='FFFFFF')
header_fill = PatternFill(start_color='2E75B6', end_color='2E75B6', fill_type='solid')
header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)

data_font = Font(name='Arial', size=10)
data_alignment = Alignment(horizontal='center', vertical='center')

thin_border = Border(
    left=Side(style='thin', color='000000'),
    right=Side(style='thin', color='000000'),
    top=Side(style='thin', color='000000'),
    bottom=Side(style='thin', color='000000')
)

pass_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
fail_fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')
warning_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')
top_fill = PatternFill(start_color='FFD700', end_color='FFD700', fill_type='solid')

# كتابة البيانات
for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), 1):
    for c_idx, value in enumerate(row, 1):
        cell = ws.cell(row=r_idx, column=c_idx, value=value)
        cell.border = thin_border
        cell.alignment = data_alignment
        
        if r_idx == 1:  # Header
            cell.font = header_font
            cell.fill = header_fill
        else:
            cell.font = data_font
            # تلوين الدرجات حسب النجاح/الرسوب
            if c_idx >= 3 and c_idx <= 8:  # أعمدة المواد
                try:
                    val = float(value)
                    if val < 50:
                        cell.fill = fail_fill
                    elif val < 60:
                        cell.fill = warning_fill
                    else:
                        cell.fill = pass_fill
                except:
                    pass
            # تلوين المعدل العام
            if c_idx == 9:
                try:
                    val = float(value)
                    if val < 50:
                        cell.fill = fail_fill
                    elif val < 60:
                        cell.fill = warning_fill
                    else:
                        cell.fill = pass_fill
                except:
                    pass
            # تلوين الترتيب الأول ذهبي
            if c_idx == 1 and r_idx == 2:
                cell.fill = top_fill

# عرض الأعمدة
ws.column_dimensions['A'].width = 8
ws.column_dimensions['B'].width = 32
for col in ['C', 'D', 'E', 'F', 'G', 'H']:
    ws.column_dimensions[col].width = 12
ws.column_dimensions['I'].width = 12
ws.column_dimensions['J'].width = 12
ws.column_dimensions['K'].width = 12
ws.column_dimensions['L'].width = 12

# ارتفاع الصف الأول
ws.row_dimensions[1].height = 30

# إضافة إحصائيات عامة
stats_row = len(df) + 4
ws.cell(row=stats_row, column=1, value="الإحصائيات العامة").font = Font(bold=True, size=14, color='2E75B6')
ws.merge_cells(start_row=stats_row, start_column=1, end_row=stats_row, end_column=3)

passed_students = len(df[df['المعدل العام'] >= 50])
total_students = len(df)

stats = [
    ('إجمالي عدد الطلاب', total_students),
    ('أعلى معدل', df['المعدل العام'].max()),
    ('أدنى معدل', df['المعدل العام'].min()),
    ('متوسط المعدلات', round(df['المعدل العام'].mean(), 2)),
    ('عدد الطلاب الناجحين (معدل ≥ 50)', passed_students),
    ('عدد الطلاب الراسبين', total_students - passed_students),
    ('نسبة النجاح الكلية', f"{round(passed_students / total_students * 100, 1)}%"),
]

for i, (label, value) in enumerate(stats):
    ws.cell(row=stats_row + 1 + i, column=1, value=label).font = Font(bold=True)
    ws.cell(row=stats_row + 1 + i, column=2, value=value)

# إحصائيات المواد
sub_stats_row = stats_row + len(stats) + 3
ws.cell(row=sub_stats_row, column=1, value="إحصائيات المواد").font = Font(bold=True, size=14, color='2E75B6')
ws.merge_cells(start_row=sub_stats_row, start_column=1, end_row=sub_stats_row, end_column=3)

headers = ['المادة', 'معدل المادة', 'نسبة النجاح']
for i, h in enumerate(headers):
    cell = ws.cell(row=sub_stats_row + 1, column=i + 1, value=h)
    cell.font = Font(bold=True)
    cell.fill = header_fill
    cell.font = header_font
    cell.border = thin_border

for i, subject in enumerate(subjects):
    avg = round(df[subject].mean(), 2)
    pass_count = len(df[df[subject] >= 50])
    pass_rate = round(pass_count / total_students * 100, 1)
    
    ws.cell(row=sub_stats_row + 2 + i, column=1, value=subject).border = thin_border
    ws.cell(row=sub_stats_row + 2 + i, column=2, value=avg).border = thin_border
    cell = ws.cell(row=sub_stats_row + 2 + i, column=3, value=f"{pass_rate}%")
    cell.border = thin_border
    
    # تلوين حسب معدل المادة
    if avg < 50:
        ws.cell(row=sub_stats_row + 2 + i, column=2).fill = fail_fill
    elif avg < 60:
        ws.cell(row=sub_stats_row + 2 + i, column=2).fill = warning_fill
    else:
        ws.cell(row=sub_stats_row + 2 + i, column=2).fill = pass_fill

# حفظ الملف
output_path = r'c:\Users\HP EliteBook\Desktop\2nd-pr\Student_Rankings.xlsx'
wb.save(output_path)

print("=" * 60)
print("تم إنشاء ملف ترتيب الطلاب بنجاح!")
print(f"المسار: {output_path}")
print("=" * 60)
print("\nترتيب الطلاب حسب المعدل (تنازلياً):")
print("-" * 60)
for idx, row in df.iterrows():
    print(f"{int(row['الترتيب']):2}. {row['اسم الطالب']:<35} المعدل: {row['المعدل العام']:.2f}  نسبة النجاح: {row['نسبة النجاح']}")
print("-" * 60)
print(f"\nإحصائيات:")
print(f"  - أعلى معدل: {df['المعدل العام'].max():.2f}")
print(f"  - أدنى معدل: {df['المعدل العام'].min():.2f}")
print(f"  - متوسط المعدلات: {df['المعدل العام'].mean():.2f}")
print(f"  - نسبة النجاح الكلية: {round(passed_students / total_students * 100, 1)}%")
