import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
import joblib

# ============================
# 1. Load Dataset
# ============================

df = pd.read_csv('diabetes.csv', sep=';')
print(df.head())

print("Jumlah baris :", df.shape[0])
print("Jumlah kolom :", df.shape[1])

# ============================
# 2. Preprocessing
# ============================

# Ganti nilai 0 (yang berarti missing) dengan median (lebih stabil)
df['SkinThickness'] = df['SkinThickness'].replace(0, df['SkinThickness'].median())
df['Insulin'] = df['Insulin'].replace(0, df['Insulin'].median())
df['BloodPressure'] = df['BloodPressure'].replace(0, df['BloodPressure'].median())
df['BMI'] = df['BMI'].replace(0, df['BMI'].median())

# Pisahkan fitur dan label
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# ============================
# 3. Scaling
# ============================

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ============================
# 4. SMOTE untuk mengatasi imbalance
# ============================

sm = SMOTE(random_state=42)
X_resampled, y_resampled = sm.fit_resample(X_scaled, y)

print("Jumlah awal:", y.value_counts().to_dict())
print("Jumlah setelah SMOTE:", pd.Series(y_resampled).value_counts().to_dict())

# ============================
# 5. Train-Test Split
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X_resampled, y_resampled, test_size=0.2, random_state=42
)

# ============================
# 6. Model Random Forest
# ============================

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=10,
    min_samples_split=5,
    class_weight=None,   # jangan balanced lagi karena sudah SMOTE
    random_state=42
)

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# ============================
# 7. Evaluasi
# ============================

print("\nAkurasi Random Forest:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

# ============================
# 8. Feature Importance
# ============================

feature_scores = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)

sns.barplot(x=feature_scores, y=feature_scores.index)
plt.xlabel('Feature Importance Score')
plt.ylabel('Features')
plt.title("Visualizing Important Features")
plt.tight_layout()
plt.show()

# ============================
# 9. Simpan model & scaler
# ============================

joblib.dump(model, 'model_rf.pkl')
joblib.dump(scaler, 'scaler.pkl')

print("\nModel dan scaler berhasil disimpan!")