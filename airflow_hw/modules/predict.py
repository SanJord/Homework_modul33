# <YOUR_IMPORTS>

import pickle
import pandas as pd
import os
import glob
import dill
import json


def load_model():
    model_files = glob.glob('G:/Users/pycharm/module33_homework/airflow_hw/data/models/cars_pipe_*.pkl')

    if not model_files:
        raise FileNotFoundError("No model files found")

    latest_model = sorted(model_files)[-1]
    print(f"Loading model: {latest_model}")

    with open(latest_model, 'rb') as f:
        model = dill.load(f)
    return model


def load_test_data():
    test_data = []
    test_folder = 'G:/Users/pycharm/module33_homework/airflow_hw/data/test/'


    for file in os.listdir(test_folder):
        if file.endswith('.json'):

            with open(os.path.join(test_folder, file), 'r', encoding='utf-8') as f:
                data = json.load(f)
                df = pd.DataFrame([data])
                test_data.append(df)
    return pd.concat(test_data, ignore_index=True)

def make_predictions(model, test_data):
    predictions = model.predict(test_data)
    return predictions

def save_predictions(test_data, predictions):
    result_df = test_data.copy()
    result_df['prediction'] = predictions
    os.makedirs('data/predictions', exist_ok=True)
    result_df.to_csv('data/predictions/predictions.csv', index=False)


def predict():
    print("Loading model...")
    model = load_model()

    print("Loading test data...")
    test_data = load_test_data()

    print("Making predictions...")
    predictions = make_predictions(model, test_data)

    print("Saving results...")
    save_predictions(test_data, predictions)

    print("Predictions saved to data/predictions/predictions.csv")


if __name__ == '__main__':
    predict()