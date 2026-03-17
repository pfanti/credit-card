import xgboost as xgb
from sklearn.model_selection import train_test_split
import pandas as pd

# 1. Preparação dos Dados
# Target: 1 (Default) / 0 (Bom Pagador)
X = df.drop(['id_cliente', 'default_90d'], axis=1)
y = df['default_90d']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y)

# 2. Treinamento com XGBoost (Excelente para dados tabulares desbalanceados)
model_cc = xgb.XGBClassifier(
    n_estimators=1000,
    learning_rate=0.01,
    max_depth=5,
    scale_pos_weight=5, # Ajuste para classes desbalanceadas (Maus vs Bons)
    objective='binary:logistic'
)

model_cc.fit(X_train, y_train)

# 3. Cálculo da Probabilidade de Default (PD)
df_test = X_test.copy()
df_test['pd'] = model_cc.predict_proba(X_test)[:, 1]

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


def generate_vintage_analysis(df):
    """
    df must contain:
    - 'origination_month': The month the credit card was issued.
    - 'performance_month': The month of observation.
    - 'is_default': Boolean (1 if the client defaulted in that month).
    """

    # Calculate the 'Mob' (Months on Book)
    df['origination_month'] = pd.to_datetime(df['origination_month'])
    df['performance_month'] = pd.to_datetime(df['performance_month'])
    df['mob'] = ((df.performance_month.dt.year - df.origination_month.dt.year) * 12 +
                 (df.performance_month.dt.month - df.origination_month.dt.month))

    # Aggregate defaults by cohort and MOB
    vintage = df.groupby(['origination_month', 'mob']).agg(
        total_accounts=('customer_id', 'nunique'),
        defaults=('is_default', 'sum')
    ).reset_index()

    # Calculate Cumulative Bad Rate
    vintage['cum_defaults'] = vintage.groupby('origination_month')['defaults'].cumsum()
    # Initial account count for the cohort
    cohort_size = vintage[vintage['mob'] == 0][['origination_month', 'total_accounts']]
    vintage = vintage.merge(cohort_size, on='origination_month', suffixes=('', '_initial'))

    vintage['bad_rate'] = vintage['cum_defaults'] / vintage['total_accounts_initial']

    # Pivot for visualization
    vintage_pivot = vintage.pivot(index='origination_month', columns='mob', values='bad_rate')
    return vintage_pivot
