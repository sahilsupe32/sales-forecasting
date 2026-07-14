import plotly.graph_objects as go
import pandas as pd

def forecast_vs_actual_chart(historical_df, forecast_df):
    """
    Plots historical sales alongside forecasted future sales.
    """
    # Aggregate historical data
    hist_weekly = (
        historical_df.groupby("Date")["Weekly_Sales"]
        .sum()
        .reset_index()
    )
    
    fig = go.Figure()

    # 1. Add Historical Data (Solid Blue Line)
    fig.add_trace(go.Scatter(
        x=hist_weekly["Date"],
        y=hist_weekly["Weekly_Sales"],
        mode='lines',
        name='Historical Actuals',
        line=dict(color='#2563EB', width=3) # Blue
    ))

    # 2. Add Forecast Data (Dashed Orange Line)
    # We aggregate it in case multiple stores/departments are in the forecast_df
    forecast_weekly = (
        forecast_df.groupby("Date")["Predicted_Sales"]
        .sum()
        .reset_index()
    )
    
    # Optional: To make the lines connect smoothly, add the last historical point to the forecast
    last_hist_point = hist_weekly.iloc[-1:]
    last_hist_point = last_hist_point.rename(columns={"Weekly_Sales": "Predicted_Sales"})
    forecast_weekly = pd.concat([last_hist_point, forecast_weekly], ignore_index=True)

    fig.add_trace(go.Scatter(
        x=forecast_weekly["Date"],
        y=forecast_weekly["Predicted_Sales"],
        mode='lines',
        name='XGBoost Forecast',
        line=dict(color='#F59E0B', width=3, dash='dash') # Orange & Dashed
    ))

    # Polish the layout
    fig.update_layout(
        template="plotly_dark",
        height=500,
        title_x=0.02,
        xaxis_title="Date",
        yaxis_title="Weekly Sales ($)",
        hovermode="x unified",
        margin=dict(l=10, r=10, t=10, b=10),
        legend=dict(
            orientation="h", 
            yanchor="bottom", 
            y=1.02, 
            xanchor="right", 
            x=1
        )
    )

    return fig