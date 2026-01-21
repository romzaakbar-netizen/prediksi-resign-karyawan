import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

print("⏳ Sedang memproses data HRD...")

# 1. Load Dataset
try:
    df = pd.read_csv('hr_data.csv')
except FileNotFoundError:
    print("❌ Error: File 'hr_data.csv' gak ketemu! Pastikan file CSV ada di folder.")
    exit()

# 2. Seleksi Fitur (Kita ambil yang penting-penting aja)
features = [
    'Age', 'DailyRate', 'DistanceFromHome', 'EnvironmentSatisfaction', 
    'JobSatisfaction', 'MaritalStatus', 'MonthlyIncome', 
    'NumCompaniesWorked', 'OverTime', 'TotalWorkingYears'
]
target = 'Attrition'

# Buang kolom yang gak kepake biar enteng
df = df[features + [target]].copy()

# 3. Encoding (Ubah Teks jadi Angka)
# Attrition (Target): Yes=1, No=0
le = LabelEncoder()
df['Attrition'] = le.fit_transform(df['Attrition'])

# MaritalStatus: Divorced=0, Married=1, Single=2 (Urutan Abjad)
# OverTime: No=0, Yes=1
categorical_cols = ['MaritalStatus', 'OverTime']

encoders = {} 
for col in categorical_cols:
    df[col] = le.fit_transform(df[col])
    print(f"✅ Kolom {col} encoded.")

# 4. Split Data (80% Latih, 20% Ujian)
X = df[features]
y = df['Attrition']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Training Model
print("🚀 Mulai melatih AI HR Analytics...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Cek Akurasi
accuracy = model.score(X_test, y_test)
print(f"🎉 Training Selesai! Akurasi: {accuracy * 100:.2f}%")

# 6. Simpan Model
with open('hr_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("💾 Model disimpan sebagai 'hr_model.pkl'")