import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

DATA_PATH = "data/train.csv"
TARGET = "Survived"
FEATURES = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]

df = pd.read_csv(DATA_PATH)

print("SHAPE:", df.shape)
print("COLUMNS:", list(df.columns))
print("DTYPES:\n", df.dtypes)
print("MISSING VALUES:\n", df.isna().sum())
print("DUPLICATES:", df.duplicated().sum())
print("HEAD:\n", df.head(3))
print("TAIL:\n", df.tail(3))
print("TARGET DISTRIBUTION:\n", df[TARGET].value_counts(dropna=False))

print("SURVIVAL BY SEX:\n", df.groupby("Sex", dropna=False)[TARGET].mean())
print("SURVIVAL BY PCLASS:\n", df.groupby("Pclass", dropna=False)[TARGET].mean())

X = df[FEATURES].copy()
y = df[TARGET].copy()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

numeric_features = ["Age", "SibSp", "Parch", "Fare"]
categorical_features = ["Pclass", "Sex", "Embarked"]

numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features),
    ]
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
    "SVM": SVC(probability=True, random_state=42),
}

results = []
fitted_pipelines = {}

for name, clf in models.items():
    pipe = Pipeline(steps=[("preprocessor", preprocessor), ("model", clf)])
    pipe.fit(X_train, y_train)
    preds = pipe.predict(X_test)
    acc = accuracy_score(y_test, preds)
    cm = confusion_matrix(y_test, preds)
    results.append({"Model": name, "Test Accuracy": round(acc, 4)})
    fitted_pipelines[name] = (pipe, cm)

results_df = pd.DataFrame(results).sort_values(by="Test Accuracy", ascending=False)
print("\nMODEL COMPARISON:\n", results_df.to_string(index=False))

best_name = results_df.iloc[0]["Model"]
best_pipe, best_cm = fitted_pipelines[best_name]

print(f"\nBEST MODEL: {best_name}")
print("CONFUSION MATRIX:\n", best_cm)

joblib.dump(best_pipe, "best_titanic_pipeline.joblib")
print("Saved best_titanic_pipeline.joblib")

reloaded = joblib.load("best_titanic_pipeline.joblib")
sample_preds = reloaded.predict(X_test.iloc[:5])
print("RELOAD CHECK (first 5 test rows):", sample_preds.tolist())