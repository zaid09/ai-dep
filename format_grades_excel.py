"""
Excel Grades Formatter
تنسيق ملف الدرجات مع عناوين إنجليزية وجداول إحصائية
"""

import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.formatting.rule import CellIsRule, FormulaRule

def format_grades_file(input_path, output_path=None):
    """
    Format an Excel grades file with:
    - English headers
    - SUM formulas for totals
    - Percentage column
    - Status column (Pass/Borderline/Fail)
    - Conditional formatting for failing students
    - Summary statistics table
    - Grade distribution table
    """
    
    if output_path is None:
        output_path = input_path
    
    # Load the workbook
    wb = openpyxl.load_workbook(input_path)
    ws = wb.active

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

    # Colors for pass/fail
    fail_fill = PatternFill(start_color='FF6B6B', end_color='FF6B6B', fill_type='solid')
    pass_fill = PatternFill(start_color='98D8AA', end_color='98D8AA', fill_type='solid')
    warning_fill = PatternFill(start_color='FFD93D', end_color='FFD93D', fill_type='solid')

    # English headers with grade distribution
    english_headers = {
        'A1': 'No.',
        'B1': 'Student Name',
        'C1': 'Attendance\n(10)',
        'D1': 'HW 1\n(5)',
        'E1': 'HW 2\n(5)',
        'F1': 'Exam\n(10)',
        'G1': 'Quiz\n(10)',
        'H1': 'Participation\n(10)',
        'I1': 'Total\n(50)',
        'J1': 'Percentage\n(%)',
        'K1': 'Status'
    }

    # Set new headers
    for cell, value in english_headers.items():
        ws[cell] = value
        ws[cell].font = header_font
        ws[cell].fill = header_fill
        ws[cell].alignment = header_alignment
        ws[cell].border = thin_border

    # Set column widths
    column_widths = {'A': 6, 'B': 30, 'C': 12, 'D': 10, 'E': 10, 'F': 10, 'G': 10, 'H': 14, 'I': 10, 'J': 12, 'K': 12}
    for col, width in column_widths.items():
        ws.column_dimensions[col].width = width

    # Set row height for header
    ws.row_dimensions[1].height = 40

    # Find the last row with student data
    last_data_row = 1
    for row in range(2, 100):
        if ws.cell(row=row, column=2).value:
            last_data_row = row

    print(f"Found {last_data_row - 1} students")

    # Update formulas and add percentage/status for each student
    for row in range(2, last_data_row + 1):
        # Fix the SUM formula in column I (Total)
        ws.cell(row=row, column=9).value = f'=SUM(C{row}:H{row})'
        
        # Add percentage formula in column J
        ws.cell(row=row, column=10).value = f'=IF(I{row}="","",I{row}/50*100)'
        ws.cell(row=row, column=10).number_format = '0.0'
        
        # Add status formula in column K
        ws.cell(row=row, column=11).value = f'=IF(I{row}="","",IF(I{row}<25,"Fail",IF(I{row}<30,"Borderline","Pass")))'
        
        # Apply styles to data cells
        for col in range(1, 12):
            cell = ws.cell(row=row, column=col)
            cell.font = data_font
            cell.alignment = data_alignment
            cell.border = thin_border

    # Add conditional formatting for status column (K)
    fail_rule = CellIsRule(operator='equal', formula=['"Fail"'], fill=fail_fill)
    ws.conditional_formatting.add(f'K2:K{last_data_row}', fail_rule)

    warning_rule = CellIsRule(operator='equal', formula=['"Borderline"'], fill=warning_fill)
    ws.conditional_formatting.add(f'K2:K{last_data_row}', warning_rule)

    pass_rule = CellIsRule(operator='equal', formula=['"Pass"'], fill=pass_fill)
    ws.conditional_formatting.add(f'K2:K{last_data_row}', pass_rule)

    # Color the Total column based on score
    total_fail_rule = FormulaRule(formula=[f'$I2<25'], fill=fail_fill)
    ws.conditional_formatting.add(f'I2:I{last_data_row}', total_fail_rule)

    total_warning_rule = FormulaRule(formula=[f'AND($I2>=25,$I2<30)'], fill=warning_fill)
    ws.conditional_formatting.add(f'I2:I{last_data_row}', total_warning_rule)

    total_pass_rule = FormulaRule(formula=[f'$I2>=30'], fill=pass_fill)
    ws.conditional_formatting.add(f'I2:I{last_data_row}', total_pass_rule)

    # Add Statistics Section
    stats_start_row = last_data_row + 3

    ws.cell(row=stats_start_row, column=1).value = "Summary Statistics"
    ws.cell(row=stats_start_row, column=1).font = Font(name='Arial', size=14, bold=True, color='2E75B6')
    ws.merge_cells(f'A{stats_start_row}:D{stats_start_row}')

    stats_headers = ['Metric', 'Value']
    stats_data = [
        ('Total Students', f'=COUNTA(B2:B{last_data_row})'),
        ('Class Average', f'=AVERAGE(I2:I{last_data_row})'),
        ('Highest Score', f'=MAX(I2:I{last_data_row})'),
        ('Lowest Score', f'=MIN(I2:I{last_data_row})'),
        ('Pass Count (≥25)', f'=COUNTIF(I2:I{last_data_row},">=25")'),
        ('Fail Count (<25)', f'=COUNTIF(I2:I{last_data_row},"<25")'),
        ('Pass Percentage', f'=COUNTIF(I2:I{last_data_row},">=25")/COUNTA(I2:I{last_data_row})*100'),
    ]

    stats_row = stats_start_row + 1
    for i, header in enumerate(stats_headers, 1):
        cell = ws.cell(row=stats_row, column=i)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border

    for i, (metric, value) in enumerate(stats_data, 1):
        metric_cell = ws.cell(row=stats_row + i, column=1)
        metric_cell.value = metric
        metric_cell.font = Font(name='Arial', size=11, bold=True)
        metric_cell.alignment = Alignment(horizontal='left', vertical='center')
        metric_cell.border = thin_border
        
        value_cell = ws.cell(row=stats_row + i, column=2)
        value_cell.value = value
        value_cell.font = data_font
        value_cell.alignment = data_alignment
        value_cell.border = thin_border
        
        if 'Percentage' in metric or 'Average' in metric:
            value_cell.number_format = '0.0'

    # Add Grade Distribution Section  
    grade_start_row = stats_start_row + len(stats_data) + 4

    ws.cell(row=grade_start_row, column=1).value = "Grade Distribution"
    ws.cell(row=grade_start_row, column=1).font = Font(name='Arial', size=14, bold=True, color='2E75B6')
    ws.merge_cells(f'A{grade_start_row}:D{grade_start_row}')

    grade_headers = ['Category', 'Score Range', 'Count', 'Percentage']
    grade_data = [
        ('Excellent', '45-50', f'=COUNTIFS(I2:I{last_data_row},">=45",I2:I{last_data_row},"<=50")'),
        ('Very Good', '40-44', f'=COUNTIFS(I2:I{last_data_row},">=40",I2:I{last_data_row},"<45")'),
        ('Good', '35-39', f'=COUNTIFS(I2:I{last_data_row},">=35",I2:I{last_data_row},"<40")'),
        ('Fair', '30-34', f'=COUNTIFS(I2:I{last_data_row},">=30",I2:I{last_data_row},"<35")'),
        ('Pass', '25-29', f'=COUNTIFS(I2:I{last_data_row},">=25",I2:I{last_data_row},"<30")'),
        ('Fail', '<25', f'=COUNTIF(I2:I{last_data_row},"<25")'),
    ]

    grade_row = grade_start_row + 1
    for i, header in enumerate(grade_headers, 1):
        cell = ws.cell(row=grade_row, column=i)
        cell.value = header
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border

    grade_colors = [
        PatternFill(start_color='1E88E5', end_color='1E88E5', fill_type='solid'),
        PatternFill(start_color='43A047', end_color='43A047', fill_type='solid'),
        PatternFill(start_color='7CB342', end_color='7CB342', fill_type='solid'),
        PatternFill(start_color='FDD835', end_color='FDD835', fill_type='solid'),
        PatternFill(start_color='FB8C00', end_color='FB8C00', fill_type='solid'),
        PatternFill(start_color='E53935', end_color='E53935', fill_type='solid'),
    ]

    for i, (category, range_val, count_formula) in enumerate(grade_data, 1):
        row_num = grade_row + i
        
        cat_cell = ws.cell(row=row_num, column=1)
        cat_cell.value = category
        cat_cell.font = Font(name='Arial', size=11, bold=True, color='FFFFFF')
        cat_cell.fill = grade_colors[i-1]
        cat_cell.alignment = data_alignment
        cat_cell.border = thin_border
        
        range_cell = ws.cell(row=row_num, column=2)
        range_cell.value = range_val
        range_cell.font = data_font
        range_cell.alignment = data_alignment
        range_cell.border = thin_border
        
        count_cell = ws.cell(row=row_num, column=3)
        count_cell.value = count_formula
        count_cell.font = data_font
        count_cell.alignment = data_alignment
        count_cell.border = thin_border
        
        pct_cell = ws.cell(row=row_num, column=4)
        pct_cell.value = f'=IF(COUNTA(I2:I{last_data_row})=0,0,C{row_num}/COUNTA(I2:I{last_data_row})*100)'
        pct_cell.font = data_font
        pct_cell.alignment = data_alignment
        pct_cell.border = thin_border
        pct_cell.number_format = '0.0"%"'

    # Freeze the header row
    ws.freeze_panes = 'A2'

    # Delete empty columns
    for col in range(12, 15):
        for row in range(1, 50):
            ws.cell(row=row, column=col).value = None

    # Save the workbook
    wb.save(output_path)
    print(f"\nFile saved successfully to: {output_path}")
    print(f"Total students: {last_data_row - 1}")
    return True


if __name__ == "__main__":
    # Default file path - change this to your file
    input_file = 'c:/Users/HP EliteBook/Desktop/ai.xlsx'
    format_grades_file(input_file)
