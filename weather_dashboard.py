import requests
import streamlit as st
import pandas as pd

# 設定儀表板標題
st.title("台灣氣象資料 Dashboard")

# ⚠️ 注意：請將 "你的授權碼" 替換為您在步驟 1 取得的 CWA API 授權碼
API_KEY = "CWA-3459151E-3EFF-4816-A6ED-DA4D207908EA"

# 讓使用者選擇城市
LOCATION = st.selectbox("選擇城市", ["臺北市", "臺中市", "高雄市"]) 

# CWA 三十六小時天氣預報 API 網址
# 使用 f-string 格式化 URL，將 API_KEY 和 LOCATION 帶入
url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization={API_KEY}&locationName={LOCATION}"

# 使用 requests 模組抓取 JSON 格式天氣資料
try:
    res = requests.get(url)
    # 檢查 HTTP 狀態碼
    if res.status_code == 200:
        data = res.json()
        
        # 提取 'location' 資訊
        # 由於這個 API 每個 locationName 只有一筆資料，所以直接取 [0]
        location = data["records"]["location"][0]
        
        # 顯示城市名稱和預報標題
        st.subheader(f"📍 {location['locationName']} 36小時預報")
        
        # 迭代 weatherElement，顯示天氣資料 (您提供的程式碼範例)
        for element in location["weatherElement"]:
            name = element["elementName"] # 氣象要素名稱 (e.g. Wx, PoP, MinT, MaxT)
            
            # 抓取第一段預報時間的資料 (index [0])
            if element["time"]:
                value = element["time"][0]["parameter"]["parameterName"]
                st.write(f"**{name}**: {value}")

            # 提示：若要顯示多段時間或繪圖，需要對 'time' 陣列進行更複雜的處理。
            
    else:
        st.error(f"API 請求失敗，狀態碼: {res.status_code}。請檢查您的授權碼是否正確。")

except requests.exceptions.RequestException as e:
    st.error(f"網路連線錯誤: {e}")

# 備註：您的作業要求包含：溫度（Temperature）、濕度（Humidity）、雨量（Precipitation）。
# 這些元素在 F-C0032-001 中對應的 elementName 分別為：
# MinT (最低溫), MaxT (最高溫), PoP (降雨機率)。
# 濕度（Humidity）和更即時的溫度可能需要使用其他資料集（例如 O-A0001-001 測站觀測資料）才能取得。
# 由於您的範例程式碼是基於 F-C0032-001，我們暫時使用其中的元素。