
import pandas as pd
from pathlib import Path

from django.conf import settings
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors


# ==========================================
# LOKASI DATASET
# ==========================================

DATASET_PATH = Path(settings.BASE_DIR) / 'dataset' / 'nutrition.csv'

NUTRITION_COLUMNS = [
    'calories',
    'proteins',
    'fat',
    'carbohydrate'
]


# ==========================================
# MEMBACA DAN MEMBERSIHKAN DATASET
# ==========================================

def load_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f'Dataset tidak ditemukan: {DATASET_PATH}'
        )

    df = pd.read_csv(DATASET_PATH)

    required_columns = [
        'id',
        'name',
        'image',
        'calories',
        'proteins',
        'fat',
        'carbohydrate'
    ]

    for column in required_columns:

        if column not in df.columns:
            raise ValueError(
                f'Kolom {column} tidak ditemukan dalam dataset.'
            )

    # Konversi data nutrisi menjadi numerik
    for column in NUTRITION_COLUMNS:

        df[column] = pd.to_numeric(
            df[column],
            errors='coerce'
        )

    df['id'] = pd.to_numeric(
        df['id'],
        errors='coerce'
    )

    # Membersihkan data kosong
    df = df.dropna(
        subset=required_columns
    ).copy()

    # Menghapus nilai nutrisi negatif
    df = df[
        (df[NUTRITION_COLUMNS] >= 0).all(axis=1)
    ].copy()

    df = df[
        df['id'] >= 0
    ].copy()

    df = df.reset_index(drop=True)

    if len(df) < 5:
        raise ValueError(
            'Jumlah data makanan tidak mencukupi.'
        )

    return df


# ==========================================
# PROFIL TUJUAN DIET
# ==========================================

def get_target_profile(df, goal, daily_calories):

    profiles = {

        'low_calorie': {
            'proteins': 0.60,
            'fat': 0.40,
            'carbohydrate': 0.50,
            'calorie_ratio': 0.25,
            'weights': [3.0, 1.0, 1.2, 1.0]
        },

        'high_protein': {
            'proteins': 0.90,
            'fat': 0.50,
            'carbohydrate': 0.50,
            'calorie_ratio': 0.30,
            'weights': [1.8, 3.0, 1.0, 1.0]
        },

        'balanced_diet': {
            'proteins': 0.50,
            'fat': 0.50,
            'carbohydrate': 0.50,
            'calorie_ratio': 0.30,
            'weights': [2.0, 1.5, 1.5, 1.5]
        },

        'low_fat': {
            'proteins': 0.60,
            'fat': 0.20,
            'carbohydrate': 0.50,
            'calorie_ratio': 0.30,
            'weights': [2.0, 1.2, 3.0, 1.0]
        }

    }

    if goal not in profiles:
        raise ValueError('Tujuan diet tidak dikenal.')

    profile = profiles[goal]

    # Target kalori personal
    target_calories = (
        daily_calories * profile['calorie_ratio']
    )

    # Target nutrisi berdasarkan persentil dataset
    target_proteins = df['proteins'].quantile(
        profile['proteins']
    )

    target_fat = df['fat'].quantile(
        profile['fat']
    )

    target_carbohydrate = df['carbohydrate'].quantile(
        profile['carbohydrate']
    )

    target = [
        target_calories,
        target_proteins,
        target_fat,
        target_carbohydrate
    ]

    return target, profile['weights']


# ==========================================
# FILTER KANDIDAT BERDASARKAN KALORI
# ==========================================

def filter_calorie_candidates(df, target_calories, n=5):

    # Batas toleransi kalori
    tolerance = max(
        50,
        target_calories * 0.20
    )

    lower_limit = max(
        0,
        target_calories - tolerance
    )

    upper_limit = target_calories + tolerance

    # Mencari makanan dalam rentang target kalori
    candidates = df[
        (df['calories'] >= lower_limit) &
        (df['calories'] <= upper_limit)
    ].copy()

    # Jika kandidat terlalu sedikit,
    # ambil makanan dengan kalori paling mendekati
    if len(candidates) < n:

        candidates = df.copy()

        candidates['calorie_difference'] = (
            candidates['calories'] - target_calories
        ).abs()

        candidates = candidates.sort_values(
            'calorie_difference'
        ).head(max(n * 10, 30))

    return candidates.reset_index(drop=True)


# ==========================================
# ALGORITMA KNN PERSONALIZED
# ==========================================

def recommend_foods(goal, daily_calories, n=5):

    # Membaca dataset
    df = load_dataset()

    daily_calories = float(daily_calories)

    if daily_calories <= 0:
        raise ValueError(
            'Kebutuhan kalori harus lebih dari nol.'
        )

    # Membuat profil target
    target, weights = get_target_profile(
        df,
        goal,
        daily_calories
    )

    target_calories = target[0]

    # Filter berdasarkan kebutuhan kalori
    candidates = filter_calorie_candidates(
        df,
        target_calories,
        n
    )

    if len(candidates) < n:
        raise ValueError(
            'Jumlah kandidat makanan tidak mencukupi.'
        )

    # Mengambil fitur nutrisi kandidat
    X = candidates[NUTRITION_COLUMNS].copy()

    # Normalisasi fitur
    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    # Normalisasi target menggunakan scaler yang sama
    target_scaled = scaler.transform([target])

    # Memberikan bobot berbeda untuk setiap fitur
    # agar tujuan diet lebih berpengaruh
    weights = pd.Series(
        weights,
        index=NUTRITION_COLUMNS
    ).values

    X_weighted = X_scaled * weights

    target_weighted = target_scaled * weights

    # Membuat model KNN
    model = NearestNeighbors(
        n_neighbors=min(n, len(candidates)),
        metric='euclidean'
    )

    model.fit(X_weighted)

    # Mencari makanan terdekat
    distances, indices = model.kneighbors(
        target_weighted
    )

    # Mengambil hasil rekomendasi
    results = candidates.iloc[
        indices[0]
    ].copy()

    recommendations = []

    for _, food in results.iterrows():

        recommendations.append({

            'id': int(food['id']),

            'name': str(food['name']),

            'image': str(food['image']),

            'calories': float(food['calories']),

            'proteins': float(food['proteins']),

            'fat': float(food['fat']),

            'carbohydrate': float(food['carbohydrate'])

        })

    return recommendations
