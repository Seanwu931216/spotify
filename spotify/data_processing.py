# data_processing.py 內容

import pandas as pd

def clean_and_feature_engineer(df: pd.DataFrame) -> pd.DataFrame:
    """
    執行日期轉換和特徵提取：
    1. 將 release_date 轉換為 datetime 格式。
    2. 提取 release_year 和 release_month 作為數值特徵。
    """
    # 複製 DataFrame，避免修改原始數據
    processed_df = df.copy() 
    
    # 1. 轉換日期格式
    if 'release_date' in processed_df.columns:
        processed_df['release_date'] = pd.to_datetime(processed_df['release_date'], errors='coerce')

        # 2. 提取年份和月份作為新的數值特徵
        processed_df['release_year'] = processed_df['release_date'].dt.year
        processed_df['release_month'] = processed_df['release_date'].dt.month
        
        print("日期轉換完成，已新增 release_year/month 欄位。")
    
    else:
        print("警告：數據中沒有 'release_date' 欄位，跳過日期處理。")

    # TODO: 在這裡加入缺失值處理、類別編碼等後續的清洗步驟
    
    return processed_df