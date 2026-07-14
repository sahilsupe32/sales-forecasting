import plotly.express as px

def sales_trend(df):
    weekly = (
        df.groupby("Date")["Weekly_Sales"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        weekly,
        x="Date",
        y="Weekly_Sales",
        title="Weekly Sales Trend",
        markers=True,
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        title_x=0.02,
        xaxis_title="Date",
        yaxis_title="Weekly Sales ($)",
        hovermode="x unified",
        margin=dict(l=10, r=10, t=50, b=10),
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=5)
    )

    return fig

def monthly_sales(df):
    monthly = (
        df.groupby("Month")["Weekly_Sales"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        monthly,
        x="Month",
        y="Weekly_Sales",
        title="Average Monthly Sales"
    )

    fig.update_layout(
        template="plotly_dark",
        height=400,
        title_x=0.02,
        margin=dict(l=10, r=10, t=50, b=10),
    )

    return fig

def holiday_sales(df):
    holiday = (
        df.groupby("Holiday_Flag")["Weekly_Sales"]
        .mean()
        .reset_index()
    )

    holiday["Holiday_Flag"] = holiday["Holiday_Flag"].replace(
        {
            0: "Non-Holiday",
            1: "Holiday"
        }
    )

    fig = px.bar(
        holiday,
        x="Holiday_Flag",
        y="Weekly_Sales",
        title="Holiday Sales Comparison"
    )

    fig.update_layout(
        template="plotly_dark",
        height=400,
        title_x=0.02,
        margin=dict(l=10, r=10, t=50, b=10),
    )

    return fig