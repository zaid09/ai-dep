
توليد بيانات افتراضية لتوربين GE Frame 9E
GE Frame 9E Gas Turbine - Synthetic Data Generator
نظام التنظيف الذاتي والصيانة التنبؤية
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# مواصفات توربين GE Frame 9E
FRAME_9E_SPECS = {
    'model': 'GE Frame 9E',
    'manufacturer': 'General Electric',
    'power_output_mw': 132,  # MW
    'heat_rate': 9950,  # BTU/kWh
    'pressure_ratio': 12.6,
    'exhaust_temp_design': 543,  # °C
    'mass_flow': 418,  # kg/s
    'speed_rpm': 3000,  # RPM (50Hz) or 3600 (60Hz)
    'compressor_stages': 17,
    'turbine_stages': 3
}


def generate_frame9e_data(num_days=365, readings_per_day=24):
    """
    توليد بيانات افتراضية لتوربين GE Frame 9E
    
    المتغيرات:
    - timestamp: الوقت والتاريخ
    - ambient_temp: درجة الحرارة المحيطة (°C)
    - compressor_inlet_temp: درجة حرارة مدخل الضاغط (°C)
    - compressor_discharge_pressure: ضغط تفريغ الضاغط (bar)
    - exhaust_temp: درجة حرارة العادم (°C)
    - turbine_speed: سرعة التوربين (RPM)
    - vibration_level: مستوى الاهتزاز (mm/s)
    - fuel_flow_rate: معدل تدفق الوقود (kg/h)
    - power_output: الطاقة المنتجة (MW)
    - operating_hours: ساعات التشغيل التراكمية
    - starts_count: عدد مرات البدء
    - filter_differential_pressure: فرق ضغط الفلتر (mbar)
    - oil_temperature: درجة حرارة الزيت (°C)
    - efficiency: كفاءة التوربين (%)
    - last_cleaning_hours: ساعات منذ آخر تنظيف (Self-Cleaning)
    - cleaning_needed: هل يحتاج تنظيف (0/1)
    - maintenance_required: هل يحتاج صيانة (0/1)
    - days_to_next_cleaning: أيام حتى التنظيف القادم
    - maintenance_type: نوع الصيانة المطلوبة
    """
    
    np.random.seed(42)
    
    total_readings = num_days * readings_per_day
    
    # توليد التواريخ
    start_date = datetime(2025, 1, 1)
    timestamps = [start_date + timedelta(hours=i) for i in range(total_readings)]
    
    # توليد درجة الحرارة المحيطة (تتغير حسب الوقت والموسم)
    hours = np.array([t.hour for t in timestamps])
    days = np.array([(t - start_date).days for t in timestamps])
    
    # درجة الحرارة المحيطة
    base_ambient = 25
    seasonal_effect = 15 * np.sin(2 * np.pi * days / 365 - np.pi/2)
    daily_effect = 8 * np.sin(2 * np.pi * (hours - 6) / 24)
    ambient_temp = base_ambient + seasonal_effect + daily_effect + np.random.normal(0, 3, total_readings)
    ambient_temp = np.clip(ambient_temp, -5, 50)
    
    # درجة حرارة مدخل الضاغط (تتأثر بالحرارة المحيطة + تأثير الفلتر)
    compressor_inlet_temp = ambient_temp + np.random.uniform(1, 5, total_readings)
    
    # حالة التشغيل (التوربين قد يكون متوقف أحياناً)
    operating = np.ones(total_readings)
    # توقفات مخططة وغير مخططة
    for i in range(0, total_readings, 720):  # كل شهر تقريباً
        if np.random.random() > 0.7:
            stop_duration = np.random.randint(4, 48)
            operating[i:min(i+stop_duration, total_readings)] = 0
    
    # سرعة التوربين (3000 RPM للتشغيل العادي - 50Hz)
    turbine_speed = np.where(operating == 1, 
                             3000 + np.random.normal(0, 5, total_readings),
                             np.random.uniform(0, 500, total_readings))
    turbine_speed = np.clip(turbine_speed, 0, 3050)
    
    # ضغط تفريغ الضاغط (يتأثر بالحمل ودرجة الحرارة)
    base_pressure = 12.6  # bar - نسبة الضغط التصميمية
    load_factor = (turbine_speed / 3000) ** 2
    temp_effect = -0.02 * (ambient_temp - 15)  # تأثير درجة الحرارة
    compressor_discharge_pressure = base_pressure * load_factor + temp_effect + np.random.normal(0, 0.2, total_readings)
    compressor_discharge_pressure = np.clip(compressor_discharge_pressure, 0, 14) * operating
    
    # تتبع التنظيف الذاتي (Self-Cleaning)
    last_cleaning = 0
    last_cleaning_hours = np.zeros(total_readings)
    cleaning_events = []
    filter_dp_base = np.zeros(total_readings)
    
    for i in range(total_readings):
        hours_since_cleaning = i - last_cleaning
        last_cleaning_hours[i] = hours_since_cleaning
        
        # فرق ضغط الفلتر يزداد مع الوقت (تراكم الأوساخ)
        filter_dp_base[i] = 15 + hours_since_cleaning * 0.05 + np.random.uniform(-2, 5)
        
        # التنظيف الذاتي يحدث عند وصول فرق الضغط لحد معين
        if filter_dp_base[i] > 45 or hours_since_cleaning > 500:
            if np.random.random() > 0.2:  # 80% احتمال تنظيف
                last_cleaning = i
                filter_dp_base[i] = 15 + np.random.uniform(0, 5)
                cleaning_events.append(i)
    
    filter_differential_pressure = np.clip(filter_dp_base, 10, 60) * np.where(operating == 1, 1, 0.1)
    
    # درجة حرارة العادم
    base_exhaust = 543  # °C - التصميمية
    # تتأثر بالحمل والكفاءة وحالة الفلتر
    degradation = 0.001 * np.cumsum(operating)  # تدهور تدريجي
    degradation = degradation - degradation.min()
    filter_effect = 0.5 * (filter_differential_pressure - 15)  # زيادة مع انسداد الفلتر
    exhaust_temp = base_exhaust + filter_effect + degradation * 0.01 + np.random.normal(0, 5, total_readings)
    exhaust_temp = np.clip(exhaust_temp, 400, 600) * np.where(operating == 1, 1, 0)
    
    # مستوى الاهتزاز (mm/s)
    base_vibration = 2.5  # mm/s - المستوى الطبيعي
    # يزداد مع التآكل ومشاكل التوازن
    wear_factor = 1 + 0.0001 * np.cumsum(operating)
    vibration_level = base_vibration * wear_factor + np.random.exponential(0.5, total_readings)
    vibration_level = np.clip(vibration_level, 0.5, 15) * np.where(operating == 1, 1, 0.1)
    
    # معدل تدفق الوقود (kg/h)
    base_fuel_flow = 35000  # kg/h عند الحمل الكامل
    fuel_flow_rate = base_fuel_flow * load_factor * (1 + 0.001 * (filter_differential_pressure - 15))
    fuel_flow_rate = fuel_flow_rate + np.random.normal(0, 500, total_readings)
    fuel_flow_rate = np.clip(fuel_flow_rate, 0, 40000) * operating
    
    # الطاقة المنتجة (MW)
    base_power = 132  # MW
    # تتأثر بدرجة الحرارة المحيطة والكفاءة
    ambient_effect = -0.7 * (ambient_temp - 15)  # كل درجة فوق 15 تقلل ~0.7%
    filter_effect_power = -0.2 * (filter_differential_pressure - 15)
    power_output = (base_power + ambient_effect + filter_effect_power) * (turbine_speed / 3000)
    power_output = power_output + np.random.normal(0, 2, total_readings)
    power_output = np.clip(power_output, 0, 140) * operating
    
    # درجة حرارة الزيت
    oil_temperature = 45 + 0.1 * power_output + 0.2 * ambient_temp + np.random.normal(0, 2, total_readings)
    oil_temperature = np.clip(oil_temperature, 30, 85)
    
    # ساعات التشغيل التراكمية
    operating_hours = np.cumsum(operating)
    
    # عدد مرات البدء
    starts_count = np.zeros(total_readings)
    current_starts = 0
    prev_operating = 0
    for i in range(total_readings):
        if operating[i] == 1 and prev_operating == 0:
            current_starts += 1
        starts_count[i] = current_starts
        prev_operating = operating[i]
    
    # كفاءة التوربين
    design_efficiency = 36.5  # %
    degradation_factor = 0.0001 * operating_hours
    filter_effect_eff = -0.1 * (filter_differential_pressure - 15)
    efficiency = design_efficiency + filter_effect_eff - degradation_factor + np.random.normal(0, 0.3, total_readings)
    efficiency = np.clip(efficiency, 25, 38) * np.where(operating == 1, 1, 0)
    
    # هل يحتاج تنظيف
    cleaning_needed = ((filter_differential_pressure > 40) | (last_cleaning_hours > 400)).astype(int)
    
    # هل يحتاج صيانة (بناءً على مؤشرات متعددة)
    maintenance_score = (
        0.25 * (vibration_level > 7) +
        0.20 * (exhaust_temp > 570) +
        0.20 * (filter_differential_pressure > 50) +
        0.15 * (efficiency < 33) +
        0.10 * (operating_hours > 8000) +
        0.10 * (starts_count > 100)
    )
    maintenance_required = (maintenance_score > 0.3).astype(int)
    
    # نوع الصيانة المطلوبة
    maintenance_type = []
    for i in range(total_readings):
        types = []
        if vibration_level[i] > 7:
            types.append('VIBRATION')
        if exhaust_temp[i] > 570:
            types.append('COMBUSTION')
        if filter_differential_pressure[i] > 50:
            types.append('FILTER')
        if efficiency[i] < 33 and operating[i] == 1:
            types.append('PERFORMANCE')
        if oil_temperature[i] > 75:
            types.append('LUBRICATION')
        maintenance_type.append('|'.join(types) if types else 'NONE')
    
    # أيام حتى التنظيف القادم
    days_to_next_cleaning = np.zeros(total_readings)
    next_cleaning_indices = cleaning_events + [total_readings]
    
    j = 0
    for i in range(total_readings):
        while j < len(next_cleaning_indices) - 1 and next_cleaning_indices[j] <= i:
            j += 1
        hours_to_next = next_cleaning_indices[j] - i
        days_to_next_cleaning[i] = hours_to_next / 24
    
    # إنشاء DataFrame
    df = pd.DataFrame({
        'timestamp': timestamps,
        'ambient_temp': np.round(ambient_temp, 2),
        'compressor_inlet_temp': np.round(compressor_inlet_temp, 2),
        'compressor_discharge_pressure': np.round(compressor_discharge_pressure, 3),
        'exhaust_temp': np.round(exhaust_temp, 2),
        'turbine_speed': np.round(turbine_speed, 1),
        'vibration_level': np.round(vibration_level, 3),
        'fuel_flow_rate': np.round(fuel_flow_rate, 1),
        'power_output': np.round(power_output, 2),
        'operating_hours': operating_hours.astype(int),
        'starts_count': starts_count.astype(int),
        'filter_differential_pressure': np.round(filter_differential_pressure, 2),
        'oil_temperature': np.round(oil_temperature, 2),
        'efficiency': np.round(efficiency, 2),
        'last_cleaning_hours': last_cleaning_hours.astype(int),
        'cleaning_needed': cleaning_needed,
        'maintenance_required': maintenance_required,
        'maintenance_type': maintenance_type,
        'days_to_next_cleaning': np.round(days_to_next_cleaning, 2),
        'operating': operating.astype(int)
    })
    
    return df


def main():
    print("=" * 70)
    print("توليد البيانات الافتراضية لتوربين GE Frame 9E")
    print("GE Frame 9E Gas Turbine - Data Generation")
    print("=" * 70)
    
    print("\n📋 مواصفات التوربين:")
    for key, value in FRAME_9E_SPECS.items():
        print(f"   {key}: {value}")
    
    # توليد البيانات
    print("\n[1] جاري توليد البيانات...")
    df = generate_frame9e_data(num_days=365, readings_per_day=24)
    
    # حفظ البيانات
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    csv_path = os.path.join(data_dir, 'frame9e_data.csv')
    df.to_csv(csv_path, index=False)
    print(f"[2] تم حفظ البيانات في: {csv_path}")
    
    # عرض معلومات البيانات
    print("\n" + "=" * 70)
    print("معلومات البيانات:")
    print("=" * 70)
    print(f"عدد السجلات: {len(df):,}")
    print(f"عدد الأعمدة: {len(df.columns)}")
    print(f"\nالأعمدة:")
    for col in df.columns:
        print(f"  - {col}: {df[col].dtype}")
    
    print("\n" + "=" * 70)
    print("إحصائيات البيانات (عند التشغيل فقط):")
    print("=" * 70)
    operating_df = df[df['operating'] == 1]
    numeric_cols = ['ambient_temp', 'exhaust_temp', 'turbine_speed', 'vibration_level',
                    'power_output', 'filter_differential_pressure', 'efficiency']
    print(operating_df[numeric_cols].describe().round(2).to_string())
    
    print("\n" + "=" * 70)
    print("عينة من البيانات (أول 5 صفوف):")
    print("=" * 70)
    print(df.head().to_string())
    
    # إحصائيات إضافية
    print("\n" + "=" * 70)
    print("إحصائيات التشغيل:")
    print("=" * 70)
    print(f"إجمالي ساعات التشغيل: {df['operating'].sum():,} ساعة")
    print(f"إجمالي مرات البدء: {df['starts_count'].max()}")
    print(f"عدد مرات التنظيف: {df['cleaning_needed'].sum()}")
    print(f"حالات تحتاج صيانة: {df['maintenance_required'].sum()}")
    
    return df


if __name__ == "__main__":
    main()
