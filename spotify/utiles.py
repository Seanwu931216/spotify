# utils.py 內容

import pandas as pd
import os

# 設置 Pandas 顯示選項，讓輸出更完整
def set_pandas_options():
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 1000)

# 定義 BASE_PATH
BASE_PATH = r'C:\Users\user\.cache\kagglehub\datasets\wardabilal\spotify-global-music-dataset-20092025\versions\1'

# 定義載入數據的函式
def load_data():
    """從指定絕對路徑載入兩個 Spotify CSV 檔案"""
    file_path_1 = os.path.join(BASE_PATH, 'spotify_data clean.csv')
    file_path_2 = os.path.join(BASE_PATH, 'track_data_final.csv')

    df_current = pd.read_csv(file_path_1)
    df_classic = pd.read_csv(file_path_2)

    return df_current, df_classic