from src.data_loader import load_data
from src.forecasting.preprocessing import prepare_time_series
from src.forecasting.visualization import plot_time_series

df = load_data()

ts = prepare_time_series(df)

plot_time_series(ts)