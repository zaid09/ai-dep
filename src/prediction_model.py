"""
نموذج التنبؤ لتوربين GE Frame 9E
GE Frame 9E Gas Turbine - Predictive Model
التنظيف الذاتي والصيانة التنبؤية
"""

import pandas as pd
import numpy as np
import os
import pickle
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingRegressor, GradientBoostingClassifier
from sklearn.metrics import (
    mean_absolute_error, mean_squared_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report
)
import warnings
warnings.filterwarnings('ignore')


class Frame9EPredictor:
    """
    نموذج التنبؤ لتوربين GE Frame 9E
    يتضمن:
    1. التنبؤ بموعد التنظيف القادم (Regression)
    2. الصيانة التنبؤية (Classification)
    3. تشخيص حالة التوربين
    """
    
    def __init__(self):
        self.cleaning_model = None
        self.maintenance_model = None
        self.scaler = StandardScaler()
        self.feature_columns = [
            'ambient_temp', 'compressor_inlet_temp', 'compressor_discharge_pressure',
            'exhaust_temp', 'turbine_speed', 'vibration_level', 'fuel_flow_rate',
            'power_output', 'operating_hours', 'filter_differential_pressure',
            'oil_temperature', 'efficiency', 'last_cleaning_hours'
        ]
        self.is_trained = False
        
    def load_data(self, data_path=None):
        """تحميل البيانات"""
        if data_path is None:
            data_path = os.path.join(
                os.path.dirname(os.path.dirname(__file__)), 
                'data', 'frame9e_data.csv'
            )
        
        print(f"[*] تحميل بيانات توربين GE Frame 9E من: {data_path}")
        df = pd.read_csv(data_path)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        print(f"[✓] تم تحميل {len(df):,} سجل")
        return df
    
    def prepare_features(self, df):
        """تحضير المتغيرات للتدريب"""
        X = df[self.feature_columns].copy()
        
        # إضافة متغيرات مشتقة خاصة بالتوربين
        X['pressure_efficiency_ratio'] = df['compressor_discharge_pressure'] / (df['efficiency'] + 1)
        X['temp_spread'] = df['exhaust_temp'] - df['compressor_inlet_temp']
        X['power_fuel_ratio'] = df['power_output'] / (df['fuel_flow_rate'] + 1) * 1000
        X['vibration_speed_index'] = df['vibration_level'] * df['turbine_speed'] / 3000
        X['filter_cleaning_urgency'] = df['last_cleaning_hours'] * df['filter_differential_pressure'] / 100
        X['heat_rate_indicator'] = df['fuel_flow_rate'] / (df['power_output'] + 1)
        
        return X
    
    def train(self, df, test_size=0.2, random_state=42):
        """تدريب النماذج على بيانات التوربين"""
        print("\n" + "=" * 70)
        print("بدء تدريب نماذج GE Frame 9E")
        print("=" * 70)
        
        # فلترة البيانات للتشغيل فقط
        df_operating = df[df['operating'] == 1].copy()
        print(f"\n[*] استخدام {len(df_operating):,} سجل (وقت التشغيل فقط)")
        
        # تحضير البيانات
        X = self.prepare_features(df_operating)
        y_cleaning = df_operating['days_to_next_cleaning']
        y_maintenance = df_operating['maintenance_required']
        
        # تقسيم البيانات
        X_train, X_test, y_clean_train, y_clean_test, y_maint_train, y_maint_test = \
            train_test_split(X, y_cleaning, y_maintenance, 
                           test_size=test_size, random_state=random_state)
        
        print(f"\n[*] حجم بيانات التدريب: {len(X_train):,}")
        print(f"[*] حجم بيانات الاختبار: {len(X_test):,}")
        
        # تطبيع البيانات
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # ========================================
        # 1. نموذج التنبؤ بموعد التنظيف القادم
        # ========================================
        print("\n" + "-" * 50)
        print("1. تدريب نموذج التنبؤ بموعد تنظيف الفلتر")
        print("-" * 50)
        
        self.cleaning_model = GradientBoostingRegressor(
            n_estimators=150,
            max_depth=8,
            learning_rate=0.1,
            min_samples_split=5,
            random_state=random_state
        )
        
        print("[*] جاري التدريب...")
        self.cleaning_model.fit(X_train_scaled, y_clean_train)
        
        # تقييم نموذج التنظيف
        y_clean_pred = self.cleaning_model.predict(X_test_scaled)
        
        mae = mean_absolute_error(y_clean_test, y_clean_pred)
        rmse = np.sqrt(mean_squared_error(y_clean_test, y_clean_pred))
        r2 = r2_score(y_clean_test, y_clean_pred)
        
        print(f"\n[✓] نتائج نموذج التنظيف:")
        print(f"    MAE (متوسط الخطأ المطلق): {mae:.2f} يوم")
        print(f"    RMSE (جذر متوسط مربع الخطأ): {rmse:.2f} يوم")
        print(f"    R² Score: {r2:.4f}")
        
        # ========================================
        # 2. نموذج الصيانة التنبؤية
        # ========================================
        print("\n" + "-" * 50)
        print("2. تدريب نموذج الصيانة التنبؤية للتوربين")
        print("-" * 50)
        
        self.maintenance_model = GradientBoostingClassifier(
            n_estimators=150,
            max_depth=6,
            learning_rate=0.1,
            min_samples_split=5,
            random_state=random_state
        )
        
        print("[*] جاري التدريب...")
        self.maintenance_model.fit(X_train_scaled, y_maint_train)
        
        # تقييم نموذج الصيانة
        y_maint_pred = self.maintenance_model.predict(X_test_scaled)
        
        accuracy = accuracy_score(y_maint_test, y_maint_pred)
        precision = precision_score(y_maint_test, y_maint_pred, zero_division=0)
        recall = recall_score(y_maint_test, y_maint_pred, zero_division=0)
        f1 = f1_score(y_maint_test, y_maint_pred, zero_division=0)
        
        print(f"\n[✓] نتائج نموذج الصيانة التنبؤية:")
        print(f"    Accuracy (الدقة): {accuracy:.4f}")
        print(f"    Precision (الإحكام): {precision:.4f}")
        print(f"    Recall (الاستدعاء): {recall:.4f}")
        print(f"    F1-Score: {f1:.4f}")
        
        print("\n[*] تقرير التصنيف:")
        print(classification_report(y_maint_test, y_maint_pred, 
                                   target_names=['لا يحتاج صيانة', 'يحتاج صيانة'],
                                   zero_division=0))
        
        # أهمية المتغيرات
        print("\n" + "-" * 50)
        print("أهمية المتغيرات في التنبؤ:")
        print("-" * 50)
        
        feature_names = list(X.columns)
        importances = self.cleaning_model.feature_importances_
        indices = np.argsort(importances)[::-1]
        
        for i, idx in enumerate(indices[:10]):
            print(f"  {i+1}. {feature_names[idx]}: {importances[idx]:.4f}")
        
        self.is_trained = True
        
        return {
            'cleaning_metrics': {'mae': mae, 'rmse': rmse, 'r2': r2},
            'maintenance_metrics': {'accuracy': accuracy, 'precision': precision, 
                                   'recall': recall, 'f1': f1}
        }
    
    def predict_next_cleaning(self, current_data):
        """التنبؤ بموعد التنظيف القادم للفلتر"""
        if not self.is_trained:
            raise ValueError("النموذج غير مدرب! قم بتدريب النموذج أولاً.")
        
        if isinstance(current_data, dict):
            current_data = pd.DataFrame([current_data])
        
        X = self.prepare_features(current_data)
        X_scaled = self.scaler.transform(X)
        
        prediction = self.cleaning_model.predict(X_scaled)[0]
        return max(0, prediction)
    
    def predict_maintenance(self, current_data):
        """التنبؤ بالحاجة للصيانة"""
        if not self.is_trained:
            raise ValueError("النموذج غير مدرب! قم بتدريب النموذج أولاً.")
        
        if isinstance(current_data, dict):
            current_data = pd.DataFrame([current_data])
        
        X = self.prepare_features(current_data)
        X_scaled = self.scaler.transform(X)
        
        prediction = self.maintenance_model.predict(X_scaled)[0]
        probability = self.maintenance_model.predict_proba(X_scaled)[0]
        
        return {
            'needs_maintenance': bool(prediction),
            'probability': probability[1],
            'status': 'يحتاج صيانة' if prediction else 'لا يحتاج صيانة'
        }
    
    def diagnose_maintenance_type(self, current_data):
        """تحديد نوع الصيانة المطلوبة"""
        if isinstance(current_data, dict):
            df = pd.DataFrame([current_data])
        else:
            df = current_data.copy()
        
        issues = []
        
        # تحليل الاهتزاز
        if df['vibration_level'].values[0] > 7:
            issues.append({'type': 'VIBRATION', 'severity': 'HIGH', 
                          'description': 'مستوى اهتزاز مرتفع - فحص التوازن والمحامل'})
        elif df['vibration_level'].values[0] > 5:
            issues.append({'type': 'VIBRATION', 'severity': 'MEDIUM', 
                          'description': 'مستوى اهتزاز متوسط - مراقبة وجدولة فحص'})
        
        # تحليل درجة حرارة العادم
        if df['exhaust_temp'].values[0] > 570:
            issues.append({'type': 'COMBUSTION', 'severity': 'HIGH', 
                          'description': 'درجة حرارة عادم مرتفعة - فحص غرف الاحتراق'})
        elif df['exhaust_temp'].values[0] > 555:
            issues.append({'type': 'COMBUSTION', 'severity': 'MEDIUM', 
                          'description': 'ارتفاع طفيف في حرارة العادم'})
        
        # تحليل فلتر الهواء
        if df['filter_differential_pressure'].values[0] > 50:
            issues.append({'type': 'FILTER', 'severity': 'HIGH', 
                          'description': 'فرق ضغط فلتر مرتفع جداً - تنظيف/استبدال فوري'})
        elif df['filter_differential_pressure'].values[0] > 40:
            issues.append({'type': 'FILTER', 'severity': 'MEDIUM', 
                          'description': 'فرق ضغط فلتر مرتفع - جدولة تنظيف'})
        
        # تحليل الكفاءة
        if df['efficiency'].values[0] < 33:
            issues.append({'type': 'PERFORMANCE', 'severity': 'HIGH', 
                          'description': 'انخفاض كفاءة التوربين - فحص شامل مطلوب'})
        elif df['efficiency'].values[0] < 35:
            issues.append({'type': 'PERFORMANCE', 'severity': 'MEDIUM', 
                          'description': 'كفاءة أقل من المثالية'})
        
        # تحليل زيت التشحيم
        if df['oil_temperature'].values[0] > 75:
            issues.append({'type': 'LUBRICATION', 'severity': 'HIGH', 
                          'description': 'درجة حرارة زيت مرتفعة - فحص نظام التبريد'})
        elif df['oil_temperature'].values[0] > 65:
            issues.append({'type': 'LUBRICATION', 'severity': 'MEDIUM', 
                          'description': 'ارتفاع درجة حرارة الزيت'})
        
        return issues
    
    def full_diagnosis(self, current_data):
        """تشخيص كامل لتوربين GE Frame 9E"""
        if isinstance(current_data, dict):
            df = pd.DataFrame([current_data])
        else:
            df = current_data.copy()
        
        cleaning_days = self.predict_next_cleaning(df)
        maintenance = self.predict_maintenance(df)
        maintenance_issues = self.diagnose_maintenance_type(df)
        
        # حساب درجة صحة التوربين
        health_score = 100
        
        # تأثير الاهتزاز
        health_score -= min(20, df['vibration_level'].values[0] * 2)
        
        # تأثير فرق ضغط الفلتر
        health_score -= min(15, max(0, df['filter_differential_pressure'].values[0] - 20) * 0.5)
        
        # تأثير الكفاءة
        efficiency_loss = max(0, 36.5 - df['efficiency'].values[0])
        health_score -= min(20, efficiency_loss * 3)
        
        # تأثير درجة حرارة العادم
        if df['exhaust_temp'].values[0] > 560:
            health_score -= (df['exhaust_temp'].values[0] - 560) * 0.5
        
        # تأثير درجة حرارة الزيت
        if df['oil_temperature'].values[0] > 60:
            health_score -= (df['oil_temperature'].values[0] - 60) * 0.3
        
        health_score = np.clip(health_score, 0, 100)
        
        diagnosis = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'turbine_model': 'GE Frame 9E',
            'days_to_cleaning': round(cleaning_days, 2),
            'hours_to_cleaning': round(cleaning_days * 24, 1),
            'maintenance': maintenance,
            'maintenance_issues': maintenance_issues,
            'turbine_health_score': round(health_score, 1),
            'recommendations': []
        }
        
        # التوصيات
        if cleaning_days < 1:
            diagnosis['recommendations'].append('🚨 تنظيف فلتر الهواء مطلوب فوراً!')
        elif cleaning_days < 3:
            diagnosis['recommendations'].append('📋 جدولة تنظيف الفلتر خلال الأيام القادمة')
        
        if maintenance['needs_maintenance']:
            diagnosis['recommendations'].append('🔧 صيانة وقائية مطلوبة')
        
        for issue in maintenance_issues:
            if issue['severity'] == 'HIGH':
                diagnosis['recommendations'].append(f"⚠️ {issue['description']}")
        
        if health_score < 70:
            diagnosis['recommendations'].append('📉 صحة التوربين منخفضة - فحص شامل مطلوب')
        
        return diagnosis
    
    def save_model(self, path=None):
        """حفظ النموذج"""
        if path is None:
            models_dir = os.path.join(
                os.path.dirname(os.path.dirname(__file__)), 'models'
            )
            os.makedirs(models_dir, exist_ok=True)
            path = os.path.join(models_dir, 'frame9e_model.pkl')
        
        model_data = {
            'cleaning_model': self.cleaning_model,
            'maintenance_model': self.maintenance_model,
            'scaler': self.scaler,
            'feature_columns': self.feature_columns,
            'is_trained': self.is_trained
        }
        
        with open(path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"[✓] تم حفظ نموذج Frame 9E في: {path}")
        return path
    
    def load_model(self, path=None):
        """تحميل النموذج المحفوظ"""
        if path is None:
            path = os.path.join(
                os.path.dirname(os.path.dirname(__file__)), 
                'models', 'frame9e_model.pkl'
            )
        
        with open(path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.cleaning_model = model_data['cleaning_model']
        self.maintenance_model = model_data['maintenance_model']
        self.scaler = model_data['scaler']
        self.feature_columns = model_data['feature_columns']
        self.is_trained = model_data['is_trained']
        
        print(f"[✓] تم تحميل نموذج Frame 9E من: {path}")


def main():
    """الدالة الرئيسية"""
    print("=" * 70)
    print("نظام التنبؤ الذكي لتوربين GE Frame 9E")
    print("GE Frame 9E Predictive Maintenance System")
    print("=" * 70)
    
    # إنشاء النموذج
    predictor = Frame9EPredictor()
    
    # تحميل البيانات
    try:
        df = predictor.load_data()
    except FileNotFoundError:
        print("\n[!] البيانات غير موجودة. جاري توليدها...")
        from generate_data import generate_frame9e_data
        df = generate_frame9e_data()
        
        data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        os.makedirs(data_dir, exist_ok=True)
        df.to_csv(os.path.join(data_dir, 'frame9e_data.csv'), index=False)
    
    # تدريب النموذج
    metrics = predictor.train(df)
    
    # حفظ النموذج
    predictor.save_model()
    
    # اختبار التنبؤ بعينة
    print("\n" + "=" * 70)
    print("اختبار التنبؤ - مثال عملي لتوربين GE Frame 9E")
    print("=" * 70)
    
    # بيانات اختبار افتراضية
    test_sample = {
        'ambient_temp': 35.0,
        'compressor_inlet_temp': 38.0,
        'compressor_discharge_pressure': 12.2,
        'exhaust_temp': 548.0,
        'turbine_speed': 2998.0,
        'vibration_level': 3.5,
        'fuel_flow_rate': 32000.0,
        'power_output': 125.0,
        'operating_hours': 5000,
        'filter_differential_pressure': 28.0,
        'oil_temperature': 55.0,
        'efficiency': 35.5,
        'last_cleaning_hours': 200
    }
    
    print("\n[*] بيانات الاختبار (GE Frame 9E):")
    for key, value in test_sample.items():
        print(f"    {key}: {value}")
    
    # التشخيص الكامل
    diagnosis = predictor.full_diagnosis(test_sample)
    
    print("\n" + "-" * 50)
    print("نتائج التشخيص:")
    print("-" * 50)
    print(f"🏭 الموديل: {diagnosis['turbine_model']}")
    print(f"📅 موعد تنظيف الفلتر: {diagnosis['days_to_cleaning']} يوم ({diagnosis['hours_to_cleaning']} ساعة)")
    print(f"🔧 حالة الصيانة: {diagnosis['maintenance']['status']}")
    print(f"   احتمالية الحاجة للصيانة: {diagnosis['maintenance']['probability']:.1%}")
    print(f"💚 صحة التوربين: {diagnosis['turbine_health_score']}%")
    
    if diagnosis['maintenance_issues']:
        print("\n⚠️ مشاكل مكتشفة:")
        for issue in diagnosis['maintenance_issues']:
            print(f"   [{issue['severity']}] {issue['type']}: {issue['description']}")
    
    if diagnosis['recommendations']:
        print("\n📋 التوصيات:")
        for rec in diagnosis['recommendations']:
            print(f"   {rec}")
    
    return predictor


if __name__ == "__main__":
    predictor = main()
