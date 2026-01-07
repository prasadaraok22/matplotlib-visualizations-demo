import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_facility_visits_day_hour(csv_path, facility_id):
    df = pd.read_csv(csv_path, parse_dates=['admission_date_time'])
    facility_data = df[df['facility_id'].astype(str) == str(facility_id)].copy()
    facility_data['date'] = facility_data['admission_date_time'].dt.date
    facility_data['hour'] = facility_data['admission_date_time'].dt.hour

    # Group by date and hour
    grouped = facility_data.groupby(['date', 'hour'])['visits'].sum().reset_index()

    # Pivot for heatmap
    pivot = grouped.pivot(index='date', columns='hour', values='visits').fillna(0)

    plt.figure(figsize=(16, 8))
    sns.heatmap(pivot, cmap='YlGnBu', linewidths=0.5, linecolor='gray')
    plt.title(f'Facility {facility_id} Visits by Day and Hour')
    plt.xlabel('Hour of Day')
    plt.ylabel('Date')
    plt.tight_layout()
    plt.show()

# Example usage
plot_facility_visits_day_hour('ed_patient_visits_data_hourly.csv', '1097444')