import openpyxl

wb = openpyxl.load_workbook('c:/Users/HP EliteBook/Desktop/ai.xlsx', data_only=True)
ws = wb.active

# Find last data row
last_row = 1
for row in range(2, 50):
    if ws.cell(row=row, column=2).value:
        last_row = row

html = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Course Grades</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, Arial, sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        h1 { 
            text-align: center; 
            color: white; 
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .card {
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            padding: 25px;
            margin-bottom: 30px;
            overflow-x: auto;
        }
        .card h2 {
            color: #2E75B6;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #2E75B6;
        }
        table { 
            width: 100%; 
            border-collapse: collapse; 
            margin-top: 10px;
        }
        th { 
            background: linear-gradient(135deg, #2E75B6, #1a5490);
            color: white; 
            padding: 15px 10px; 
            text-align: center;
            font-weight: bold;
            font-size: 0.95em;
        }
        td { 
            padding: 12px 10px; 
            text-align: center; 
            border-bottom: 1px solid #e0e0e0;
        }
        tr:nth-child(even) { background-color: #f8f9fa; }
        tr:hover { background-color: #e3f2fd; }
        .pass { background-color: #98D8AA !important; color: #1b5e20; font-weight: bold; }
        .fail { background-color: #FF6B6B !important; color: #b71c1c; font-weight: bold; }
        .borderline { background-color: #FFD93D !important; color: #f57f17; font-weight: bold; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; }
        .stat-box {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        .stat-box h3 { font-size: 2em; margin-bottom: 5px; }
        .stat-box p { opacity: 0.9; }
        .grade-excellent { background: #1E88E5 !important; color: white; }
        .grade-vgood { background: #43A047 !important; color: white; }
        .grade-good { background: #7CB342 !important; color: white; }
        .grade-fair { background: #FDD835 !important; color: #333; }
        .grade-pass { background: #FB8C00 !important; color: white; }
        .grade-fail { background: #E53935 !important; color: white; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎓 AI Course - Student Grades</h1>
        
        <div class="card">
            <h2>📊 Student Grades Table</h2>
            <table>
                <thead>
                    <tr>
                        <th>No.</th>
                        <th>Student Name</th>
                        <th>Attendance<br>(10)</th>
                        <th>HW 1<br>(5)</th>
                        <th>HW 2<br>(5)</th>
                        <th>Exam<br>(10)</th>
                        <th>Quiz<br>(10)</th>
                        <th>Participation<br>(10)</th>
                        <th>Total<br>(50)</th>
                        <th>Percentage<br>(%)</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
'''

# Add student rows
totals = []
for row in range(2, last_row + 1):
    total = 0
    for col in range(3, 9):
        val = ws.cell(row=row, column=col).value
        if val:
            total += float(val)
    totals.append(total)
    
    percentage = (total / 50) * 100
    if total < 25:
        status = 'Fail'
        status_class = 'fail'
    elif total < 30:
        status = 'Borderline'
        status_class = 'borderline'
    else:
        status = 'Pass'
        status_class = 'pass'
    
    html += f'                    <tr>\n'
    for col in range(1, 9):
        val = ws.cell(row=row, column=col).value
        val = val if val else '-'
        html += f'                        <td>{val}</td>\n'
    html += f'                        <td class="{status_class}">{total:.1f}</td>\n'
    html += f'                        <td>{percentage:.1f}%</td>\n'
    html += f'                        <td class="{status_class}">{status}</td>\n'
    html += f'                    </tr>\n'

# Calculate stats
num_students = len(totals)
avg = sum(totals) / num_students if num_students > 0 else 0
max_score = max(totals) if totals else 0
min_score = min(totals) if totals else 0
pass_count = sum(1 for t in totals if t >= 25)
fail_count = sum(1 for t in totals if t < 25)

html += '''                </tbody>
            </table>
        </div>
        
        <div class="card">
            <h2>📈 Summary Statistics</h2>
            <div class="stats-grid">
'''

html += f'''                <div class="stat-box">
                    <h3>{num_students}</h3>
                    <p>Total Students</p>
                </div>
                <div class="stat-box">
                    <h3>{avg:.1f}</h3>
                    <p>Class Average</p>
                </div>
                <div class="stat-box">
                    <h3>{max_score:.1f}</h3>
                    <p>Highest Score</p>
                </div>
                <div class="stat-box">
                    <h3>{min_score:.1f}</h3>
                    <p>Lowest Score</p>
                </div>
                <div class="stat-box">
                    <h3>{pass_count}</h3>
                    <p>Pass Count (≥25)</p>
                </div>
                <div class="stat-box">
                    <h3>{fail_count}</h3>
                    <p>Fail Count (<25)</p>
                </div>
'''

html += '''            </div>
        </div>
        
        <div class="card">
            <h2>🏆 Grade Distribution</h2>
            <table>
                <thead>
                    <tr>
                        <th>Category</th>
                        <th>Score Range</th>
                        <th>Count</th>
                        <th>Percentage</th>
                    </tr>
                </thead>
                <tbody>
'''

# Grade distribution
grades = [
    ('Excellent', '45-50', sum(1 for t in totals if 45 <= t <= 50), 'grade-excellent'),
    ('Very Good', '40-44', sum(1 for t in totals if 40 <= t < 45), 'grade-vgood'),
    ('Good', '35-39', sum(1 for t in totals if 35 <= t < 40), 'grade-good'),
    ('Fair', '30-34', sum(1 for t in totals if 30 <= t < 35), 'grade-fair'),
    ('Pass', '25-29', sum(1 for t in totals if 25 <= t < 30), 'grade-pass'),
    ('Fail', '<25', sum(1 for t in totals if t < 25), 'grade-fail'),
]

for cat, range_val, count, cls in grades:
    pct = (count / num_students * 100) if num_students > 0 else 0
    html += f'''                    <tr>
                        <td class="{cls}">{cat}</td>
                        <td>{range_val}</td>
                        <td>{count}</td>
                        <td>{pct:.1f}%</td>
                    </tr>
'''

html += '''                </tbody>
            </table>
        </div>
    </div>
</body>
</html>'''

with open('c:/Users/HP EliteBook/Desktop/ai_grades.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('HTML file saved to: c:/Users/HP EliteBook/Desktop/ai_grades.html')
