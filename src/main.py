"""
الملف الرئيسي لنظام توربين GE Frame 9E
Main Application - GE Frame 9E Predictive Maintenance System
"""

import os
import sys

# إضافة مسار المشروع
sys.path.insert(0, os.path.dirname(__file__))

from generate_data import generate_frame9e_data, FRAME_9E_SPECS
from prediction_model import Frame9EPredictor


def run_full_pipeline():
    """
    تشغيل النظام الكامل لتوربين GE Frame 9E
    1. توليد البيانات
    2. تدريب النموذج
    3. اختبار التنبؤات
    """
    print("\n" + "⚡" * 35)
    print("\n   نظام الصيانة التنبؤية لتوربين GE Frame 9E")
    print("   GE Frame 9E Predictive Maintenance System")
    print("\n" + "⚡" * 35)
    
    # عرض مواصفات التوربين
    print("\n\n" + "═" * 70)
    print("مواصفات التوربين GE Frame 9E:")
    print("═" * 70)
    for key, value in FRAME_9E_SPECS.items():
        print(f"   {key}: {value}")
    
    # المرحلة 1: توليد البيانات
    print("\n\n" + "═" * 70)
    print("المرحلة 1: توليد البيانات الافتراضية")
    print("═" * 70)
    
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    df = generate_frame9e_data(num_days=365, readings_per_day=24)
    csv_path = os.path.join(data_dir, 'frame9e_data.csv')
    df.to_csv(csv_path, index=False)
    
    print(f"[✓] تم توليد {len(df):,} سجل")
    print(f"[✓] تم حفظ البيانات في: {csv_path}")
    
    # المرحلة 2: تدريب النموذج
    print("\n\n" + "═" * 70)
    print("المرحلة 2: تدريب نماذج الذكاء الاصطناعي")
    print("═" * 70)
    
    predictor = Frame9EPredictor()
    predictor.load_data(csv_path)
    metrics = predictor.train(df)
    predictor.save_model()
    
    # المرحلة 3: التنبؤات التفاعلية
    print("\n\n" + "═" * 70)
    print("المرحلة 3: اختبار التنبؤات")
    print("═" * 70)
    
    # سيناريوهات اختبار مختلفة لتوربين GE Frame 9E
    test_scenarios = [
        {
            'name': '✅ حالة تشغيل طبيعية',
            'data': {
                'ambient_temp': 30.0,
                'compressor_inlet_temp': 33.0,
                'compressor_discharge_pressure': 12.4,
                'exhaust_temp': 540.0,
                'turbine_speed': 3000.0,
                'vibration_level': 2.8,
                'fuel_flow_rate': 33000.0,
                'power_output': 128.0,
                'operating_hours': 3000,
                'filter_differential_pressure': 22.0,
                'oil_temperature': 52.0,
                'efficiency': 36.0,
                'last_cleaning_hours': 100
            }
        },
        {
            'name': '⚠️ حالة تحتاج تنظيف فلتر',
            'data': {
                'ambient_temp': 38.0,
                'compressor_inlet_temp': 42.0,
                'compressor_discharge_pressure': 11.8,
                'exhaust_temp': 555.0,
                'turbine_speed': 2995.0,
                'vibration_level': 4.2,
                'fuel_flow_rate': 34500.0,
                'power_output': 118.0,
                'operating_hours': 6000,
                'filter_differential_pressure': 45.0,
                'oil_temperature': 62.0,
                'efficiency': 34.0,
                'last_cleaning_hours': 450
            }
        },
        {
            'name': '🚨 حالة طوارئ - صيانة فورية',
            'data': {
                'ambient_temp': 42.0,
                'compressor_inlet_temp': 47.0,
                'compressor_discharge_pressure': 11.0,
                'exhaust_temp': 575.0,
                'turbine_speed': 2990.0,
                'vibration_level': 8.5,
                'fuel_flow_rate': 36000.0,
                'power_output': 105.0,
                'operating_hours': 9000,
                'filter_differential_pressure': 55.0,
                'oil_temperature': 78.0,
                'efficiency': 31.0,
                'last_cleaning_hours': 600
            }
        }
    ]
    
    for scenario in test_scenarios:
        print(f"\n\n{'─' * 60}")
        print(f"📊 السيناريو: {scenario['name']}")
        print('─' * 60)
        
        diagnosis = predictor.full_diagnosis(scenario['data'])
        
        print(f"\n📈 قراءات التوربين:")
        print(f"   🌡️ درجة الحرارة المحيطة: {scenario['data']['ambient_temp']}°C")
        print(f"   🔥 درجة حرارة العادم: {scenario['data']['exhaust_temp']}°C")
        print(f"   ⚙️ سرعة التوربين: {scenario['data']['turbine_speed']} RPM")
        print(f"   📊 ضغط الضاغط: {scenario['data']['compressor_discharge_pressure']} bar")
        print(f"   📳 مستوى الاهتزاز: {scenario['data']['vibration_level']} mm/s")
        print(f"   ⛽ معدل الوقود: {scenario['data']['fuel_flow_rate']} kg/h")
        print(f"   ⚡ الطاقة المنتجة: {scenario['data']['power_output']} MW")
        print(f"   🎯 كفاءة التوربين: {scenario['data']['efficiency']}%")
        print(f"   🔘 فرق ضغط الفلتر: {scenario['data']['filter_differential_pressure']} mbar")
        print(f"   🛢️ درجة حرارة الزيت: {scenario['data']['oil_temperature']}°C")
        print(f"   ⏱️ ساعات التشغيل: {scenario['data']['operating_hours']}")
        
        print(f"\n🔮 نتائج التنبؤ:")
        print(f"   📅 تنظيف الفلتر بعد: {diagnosis['days_to_cleaning']} يوم")
        print(f"   🔧 حالة الصيانة: {diagnosis['maintenance']['status']}")
        print(f"   📊 احتمالية الصيانة: {diagnosis['maintenance']['probability']:.1%}")
        print(f"   💚 صحة التوربين: {diagnosis['turbine_health_score']}%")
        
        if diagnosis['maintenance_issues']:
            print(f"\n⚠️ مشاكل مكتشفة:")
            for issue in diagnosis['maintenance_issues']:
                severity_icon = "🔴" if issue['severity'] == 'HIGH' else "🟡"
                print(f"   {severity_icon} [{issue['type']}] {issue['description']}")
        
        if diagnosis['recommendations']:
            print(f"\n📋 التوصيات:")
            for rec in diagnosis['recommendations']:
                print(f"   {rec}")
    
    print("\n\n" + "═" * 70)
    print("✅ اكتمل تشغيل نظام GE Frame 9E بنجاح!")
    print("═" * 70)
    
    return predictor


def interactive_mode(predictor=None):
    """
    الوضع التفاعلي - إدخال بيانات يدوية للتنبؤ
    """
    if predictor is None:
        predictor = Frame9EPredictor()
        predictor.load_model()
    
    print("\n" + "═" * 70)
    print("الوضع التفاعلي - أدخل قراءات توربين GE Frame 9E")
    print("═" * 70)
    
    while True:
        print("\n📝 أدخل قراءات التوربين (أو 'خروج' للإنهاء):")
        
        try:
            temp = input("   درجة الحرارة المحيطة (°C): ")
            if temp.lower() in ['خروج', 'exit', 'q']:
                break
            
            data = {
                'ambient_temp': float(temp),
                'compressor_inlet_temp': float(input("   درجة حرارة مدخل الضاغط (°C): ")),
                'compressor_discharge_pressure': float(input("   ضغط تفريغ الضاغط (bar): ")),
                'exhaust_temp': float(input("   درجة حرارة العادم (°C): ")),
                'turbine_speed': float(input("   سرعة التوربين (RPM): ")),
                'vibration_level': float(input("   مستوى الاهتزاز (mm/s): ")),
                'fuel_flow_rate': float(input("   معدل تدفق الوقود (kg/h): ")),
                'power_output': float(input("   الطاقة المنتجة (MW): ")),
                'operating_hours': int(input("   ساعات التشغيل: ")),
                'filter_differential_pressure': float(input("   فرق ضغط الفلتر (mbar): ")),
                'oil_temperature': float(input("   درجة حرارة الزيت (°C): ")),
                'efficiency': float(input("   كفاءة التوربين (%): ")),
                'last_cleaning_hours': int(input("   ساعات منذ آخر تنظيف: "))
            }
            
            diagnosis = predictor.full_diagnosis(data)
            
            print(f"\n{'─' * 60}")
            print("🔮 نتائج تشخيص GE Frame 9E:")
            print(f"   📅 تنظيف الفلتر بعد: {diagnosis['days_to_cleaning']} يوم")
            print(f"   🔧 الصيانة: {diagnosis['maintenance']['status']}")
            print(f"   💚 صحة التوربين: {diagnosis['turbine_health_score']}%")
            
            if diagnosis['maintenance_issues']:
                print("\n⚠️ مشاكل مكتشفة:")
                for issue in diagnosis['maintenance_issues']:
                    print(f"   [{issue['severity']}] {issue['description']}")
            
            if diagnosis['recommendations']:
                print("\n📋 التوصيات:")
                for rec in diagnosis['recommendations']:
                    print(f"   {rec}")
                    
        except ValueError as e:
            print(f"❌ خطأ في الإدخال: {e}")
        except KeyboardInterrupt:
            break
    
    print("\n👋 شكراً لاستخدام نظام GE Frame 9E!")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='نظام الصيانة التنبؤية لتوربين GE Frame 9E')
    parser.add_argument('--mode', choices=['full', 'train', 'predict', 'interactive'],
                       default='full', help='وضع التشغيل')
    
    args = parser.parse_args()
    
    if args.mode == 'full':
        predictor = run_full_pipeline()
    elif args.mode == 'train':
        from prediction_model import main as train_main
        train_main()
    elif args.mode == 'predict':
        predictor = Frame9EPredictor()
        predictor.load_model()
        interactive_mode(predictor)
    elif args.mode == 'interactive':
        interactive_mode()
