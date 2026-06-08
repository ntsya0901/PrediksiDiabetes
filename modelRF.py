import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
import joblib

df = pd.read_csv('diabetes.csv', sep=';')
print(df.head())

print("Jumlah baris :", df.shape[0])
print("Jumlah kolom :", df.shape[1])

# ============================
# Preprocessing
# ============================

df['SkinThickness'] = df['SkinThickness'].replace(0, df['SkinThickness'].mean())
df['Insulin'] = df['Insulin'].replace(0, df['Insulin'].mean())

# Pisahkan fitur dan label
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# ============================
# Standardisasi (Scaler)
# ============================

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ============================
# Split data 80% train dan 20% test
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# ============================
# Model Random Forest
# ============================

model = RandomForestClassifier(
    n_estimators=500,
    max_depth=10,
    min_samples_split=5,
    random_state=42
)

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# ============================
# Evaluasi
# ============================

print("Akurasi Random Forest:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

# ============================
# Feature Importance
# ============================

feature_scores = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)

sns.barplot(x=feature_scores, y=feature_scores.index)
plt.xlabel('Feature Importance Score')
plt.ylabel('Features')
plt.title("Visualizing Important Features")
plt.tight_layout()
plt.show()
