import pandas as pd
import matplotlib.pyplot as plt

# Function to read EPW file and return DataFrame
def read_epw(epw_file):
    with open(epw_file, 'r', encoding='latin1') as f:
        lines = f.readlines()

    # Skip header (first 8 lines)
    data = [line.strip().split(',') for line in lines[8:]]

    # EPW column names (standard)
    columns = [
        "Year", "Month", "Day", "Hour", "Minute", "DataSource",
        "DryBulb_C", "DewPoint_C", "RelHum_%", "AtmosPressure_Pa",
        "ExtHorizRad_Wm2", "ExtDirRad_Wm2", "HorzIRSky_Wm2", "GlobHorizRad_Wm2",
        "DirNormRad_Wm2", "DiffHorizRad_Wm2", "GlobHorizIllum_lux",
        "DirNormIllum_lux", "DiffHorizIllum_lux", "ZenithLuminance_cd/m2",
        "WindDir_deg", "WindSpeed_m/s", "TotSkyCvr_tenths", "OpaqSkyCvr_tenths",
        "Visibility_km", "Ceiling_hm", "PresWeathObs", "PresWeathCodes",
        "Precip_Water_mm", "AerosolOptDepth_thousandths", "SnowDepth_cm",
        "DaysSinceLastSnow", "Albedo", "LiquidPrecip_mm"
    ]

    df = pd.DataFrame(data, columns=columns)

    # Convert numeric columns
    for col in columns:
        df[col] = pd.to_numeric(df[col], errors='ignore')

    # Create datetime index
    df["Datetime"] = pd.to_datetime(
        dict(year=df.Year, month=df.Month, day=df.Day, hour=df.Hour-1, minute=df.Minute)
    )
    df.set_index("Datetime", inplace=True)

    return df

# Load your EPW file (change path to your file)
epw_path = "POL_MA_Zakopane.126250_IMGW.epw"
df = read_epw(epw_path)

# Example plots (hourly data)
plt.figure(figsize=(12,5))
plt.plot(df.index, df["DryBulb_C"], label="Dry Bulb Temp (°C)", alpha=0.5)
plt.title("Outdoor Temperature Over the Year (Hourly)")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df.index, df["RelHum_%"], color='blue', label="Relative Humidity (%)", alpha=0.5)
plt.title("Relative Humidity Over the Year (Hourly)")
plt.xlabel("Date")
plt.ylabel("Humidity (%)")
plt.legend()
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df.index, df["GlobHorizRad_Wm2"], color='orange', label="Global Horizontal Radiation (W/m²)", alpha=0.5)
plt.title("Solar Radiation Over the Year (Hourly)")
plt.xlabel("Date")
plt.ylabel("Radiation (W/m²)")
plt.legend()
plt.show()

# Monthly averages
monthly = df.resample('M').mean(numeric_only=True)

plt.figure(figsize=(12,5))
plt.plot(monthly.index, monthly["DryBulb_C"], marker='o', label="Avg Dry Bulb Temp (°C)")
plt.title("Monthly Average Outdoor Temperature")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()

plt.figure(figsize=(12,5))
plt.plot(monthly.index, monthly["RelHum_%"], marker='o', color='blue', label="Avg Relative Humidity (%)")
plt.title("Monthly Average Relative Humidity")
plt.xlabel("Month")
plt.ylabel("Humidity (%)")
plt.legend()
plt.show()

plt.figure(figsize=(12,5))
plt.plot(monthly.index, monthly["GlobHorizRad_Wm2"], marker='o', color='orange', label="Avg Global Horiz. Radiation (W/m²)")
plt.title("Monthly Average Solar Radiation")
plt.xlabel("Month")
plt.ylabel("Radiation (W/m²)")
plt.legend()
plt.show()
