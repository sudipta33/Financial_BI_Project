"""Advanced Plotly financial visualizations for growth and profitability."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from config import IMAGES_DIR, OUTPUT_FILES
from logger import get_logger

logger = get_logger(__name__)

PLOTLY_DIR = IMAGES_DIR / "plotly_advanced"
COLORWAY = [
    "#2563EB",
    "#16A34A",
    "#F59E0B",
    "#DC2626",
    "#7C3AED",
    "#0891B2",
    "#475569",
    "#DB2777",
]


def _load_kpis() -> pd.DataFrame:
    """Load KPI data and add presentation fields for Plotly charts."""
    kpis = pd.read_csv(OUTPUT_FILES["kpi_summary"])
    kpis = kpis.sort_values(["ticker", "fiscal_year"]).copy()
    percent_columns = [
        "revenue_growth_pct",
        "profit_margin",
        "gross_margin",
        "operating_margin",
        "ebitda_margin",
        "free_cash_flow_margin",
        "revenue_cagr",
        "rd_intensity",
    ]
    for column in percent_columns:
        if column in kpis:
            kpis[f"{column}_label"] = (kpis[column] * 100).round(1)

    baseline = kpis.groupby("ticker")["revenue"].transform("first")
    kpis["revenue_index"] = kpis["revenue"] / baseline * 100
    kpis["revenue_growth_pct_plot"] = kpis["revenue_growth_pct"].fillna(0)
    return kpis


def _write_html(fig: go.Figure, output_path: Path) -> None:
    """Apply common export options and save a Plotly figure."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(
        output_path,
        include_plotlyjs=True,
        full_html=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "filename": output_path.stem,
                "height": 900,
                "width": 1400,
                "scale": 2,
            },
        },
    )


def _apply_financial_theme(fig: go.Figure, title: str, height: int = 820) -> go.Figure:
    """Apply a consistent executive BI look to Plotly outputs."""
    fig.update_layout(
        title={
            "text": title,
            "x": 0.02,
            "xanchor": "left",
            "font": {"size": 22, "color": "#0F172A"},
        },
        height=height,
        template="plotly_white",
        colorway=COLORWAY,
        paper_bgcolor="#F8FAFC",
        plot_bgcolor="#FFFFFF",
        margin={"l": 70, "r": 40, "t": 90, "b": 70},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "right",
            "x": 1,
        },
        font={"family": "Segoe UI, Arial, sans-serif", "size": 12, "color": "#0F172A"},
        hovermode="x unified",
    )
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1")
    fig.update_yaxes(gridcolor="#E2E8F0", zerolinecolor="#CBD5E1")
    return fig


def create_revenue_growth_dashboard(kpis: pd.DataFrame) -> Path:
    """Build a multi-panel revenue growth dashboard."""
    latest_year = int(kpis["fiscal_year"].max())
    latest = kpis[kpis["fiscal_year"] == latest_year].sort_values("revenue_cagr", ascending=True)

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            "Revenue Trend, USD Billions",
            "Revenue Indexed to 2019 = 100",
            "YoY Revenue Growth",
            f"Revenue CAGR Ranking, 2019-{latest_year}",
        ),
        specs=[
            [{"type": "scatter"}, {"type": "scatter"}],
            [{"type": "bar"}, {"type": "bar"}],
        ],
        horizontal_spacing=0.10,
        vertical_spacing=0.16,
    )

    for ticker, group in kpis.groupby("ticker"):
        group = group.sort_values("fiscal_year")
        fig.add_trace(
            go.Scatter(
                x=group["fiscal_year"],
                y=group["revenue"],
                mode="lines+markers",
                name=ticker,
                customdata=np.stack([group["display_name"], group["revenue_growth_pct_label"]], axis=-1),
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "Fiscal Year: %{x}<br>"
                    "Revenue: $%{y:,.1f}B<br>"
                    "YoY Growth: %{customdata[1]:.1f}%<extra></extra>"
                ),
            ),
            row=1,
            col=1,
        )
        fig.add_trace(
            go.Scatter(
                x=group["fiscal_year"],
                y=group["revenue_index"],
                mode="lines+markers",
                name=f"{ticker} Index",
                showlegend=False,
                hovertemplate="<b>" + ticker + "</b><br>Year: %{x}<br>Index: %{y:.1f}<extra></extra>",
            ),
            row=1,
            col=2,
        )

    yoy = kpis[kpis["fiscal_year"] > kpis["fiscal_year"].min()].copy()
    fig.add_trace(
        go.Bar(
            x=[yoy["fiscal_year"], yoy["ticker"]],
            y=yoy["revenue_growth_pct"] * 100,
            marker_color=yoy["revenue_growth_pct"].apply(lambda value: "#16A34A" if value >= 0 else "#DC2626"),
            name="YoY Growth",
            showlegend=False,
            customdata=np.stack([yoy["display_name"], yoy["revenue"]], axis=-1),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Fiscal Year: %{x}<br>"
                "Revenue: $%{customdata[1]:,.1f}B<br>"
                "YoY Growth: %{y:.1f}%<extra></extra>"
            ),
        ),
        row=2,
        col=1,
    )

    fig.add_trace(
        go.Bar(
            x=latest["revenue_cagr"] * 100,
            y=latest["display_name"],
            orientation="h",
            marker_color="#2563EB",
            name="Revenue CAGR",
            showlegend=False,
            hovertemplate="<b>%{y}</b><br>CAGR: %{x:.1f}%<extra></extra>",
        ),
        row=2,
        col=2,
    )

    fig.add_hline(y=0, line_width=1, line_dash="dash", line_color="#64748B", row=2, col=1)
    fig.update_yaxes(title_text="USD billions", row=1, col=1)
    fig.update_yaxes(title_text="Index", row=1, col=2)
    fig.update_yaxes(title_text="YoY growth %", row=2, col=1)
    fig.update_xaxes(title_text="Revenue CAGR %", row=2, col=2)

    _apply_financial_theme(fig, "Advanced Revenue Growth Analysis")
    output_path = PLOTLY_DIR / "advanced_revenue_growth_dashboard.html"
    _write_html(fig, output_path)
    return output_path


def create_profitability_dashboard(kpis: pd.DataFrame) -> Path:
    """Build a profitability dashboard focused on margins and cash conversion."""
    latest_year = int(kpis["fiscal_year"].max())
    latest = kpis[kpis["fiscal_year"] == latest_year].copy()
    latest = latest.sort_values("profit_margin", ascending=False)

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            "Profit Margin Trend",
            f"Latest-Year Margin Stack, {latest_year}",
            "EBITDA Margin vs Free Cash Flow Margin",
            "Profitability Heatmap",
        ),
        specs=[
            [{"type": "scatter"}, {"type": "bar"}],
            [{"type": "scatter"}, {"type": "heatmap"}],
        ],
        horizontal_spacing=0.11,
        vertical_spacing=0.16,
    )

    for ticker, group in kpis.groupby("ticker"):
        group = group.sort_values("fiscal_year")
        fig.add_trace(
            go.Scatter(
                x=group["fiscal_year"],
                y=group["profit_margin"] * 100,
                mode="lines+markers",
                name=ticker,
                customdata=np.stack([group["display_name"], group["net_income"], group["revenue"]], axis=-1),
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "Fiscal Year: %{x}<br>"
                    "Profit Margin: %{y:.1f}%<br>"
                    "Net Income: $%{customdata[1]:,.1f}B<br>"
                    "Revenue: $%{customdata[2]:,.1f}B<extra></extra>"
                ),
            ),
            row=1,
            col=1,
        )

    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["gross_margin"] * 100,
            name="Gross Margin",
            marker_color="#2563EB",
            hovertemplate="<b>%{x}</b><br>Gross Margin: %{y:.1f}%<extra></extra>",
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["ebitda_margin"] * 100,
            name="EBITDA Margin",
            marker_color="#16A34A",
            hovertemplate="<b>%{x}</b><br>EBITDA Margin: %{y:.1f}%<extra></extra>",
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["profit_margin"] * 100,
            name="Profit Margin",
            marker_color="#F59E0B",
            hovertemplate="<b>%{x}</b><br>Profit Margin: %{y:.1f}%<extra></extra>",
        ),
        row=1,
        col=2,
    )

    fig.add_trace(
        go.Scatter(
            x=latest["ebitda_margin"] * 100,
            y=latest["free_cash_flow_margin"] * 100,
            mode="markers+text",
            text=latest["ticker"],
            textposition="top center",
            marker={
                "size": np.clip(latest["market_cap"] / latest["market_cap"].max() * 55, 14, 55),
                "color": latest["profit_margin"] * 100,
                "colorscale": "Viridis",
                "showscale": True,
                "colorbar": {"title": "Profit %"},
                "line": {"color": "#FFFFFF", "width": 1.5},
            },
            name="Cash Conversion",
            showlegend=False,
            customdata=np.stack([latest["display_name"], latest["market_cap"], latest["revenue"]], axis=-1),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "EBITDA Margin: %{x:.1f}%<br>"
                "FCF Margin: %{y:.1f}%<br>"
                "Market Cap: $%{customdata[1]:,.1f}B<br>"
                "Revenue: $%{customdata[2]:,.1f}B<extra></extra>"
            ),
        ),
        row=2,
        col=1,
    )

    heatmap = kpis.pivot(index="display_name", columns="fiscal_year", values="profit_margin") * 100
    fig.add_trace(
        go.Heatmap(
            z=heatmap.values,
            x=heatmap.columns,
            y=heatmap.index,
            colorscale="RdYlGn",
            colorbar={"title": "Profit %"},
            hovertemplate="<b>%{y}</b><br>Fiscal Year: %{x}<br>Profit Margin: %{z:.1f}%<extra></extra>",
        ),
        row=2,
        col=2,
    )

    fig.update_layout(barmode="group")
    fig.update_yaxes(title_text="Profit margin %", row=1, col=1)
    fig.update_yaxes(title_text="Margin %", row=1, col=2)
    fig.update_xaxes(title_text="EBITDA margin %", row=2, col=1)
    fig.update_yaxes(title_text="FCF margin %", row=2, col=1)

    _apply_financial_theme(fig, "Advanced Profitability Analysis", height=860)
    fig.update_xaxes(tickangle=-30, row=1, col=2)
    output_path = PLOTLY_DIR / "advanced_profitability_dashboard.html"
    _write_html(fig, output_path)
    return output_path


def create_growth_profitability_matrix(kpis: pd.DataFrame) -> Path:
    """Create an executive quadrant chart for growth versus profitability."""
    latest_year = int(kpis["fiscal_year"].max())
    latest = kpis[kpis["fiscal_year"] == latest_year].copy()
    cagr_median = latest["revenue_cagr"].median() * 100
    margin_median = latest["profit_margin"].median() * 100

    latest["quadrant"] = np.select(
        [
            (latest["revenue_cagr"] * 100 >= cagr_median) & (latest["profit_margin"] * 100 >= margin_median),
            (latest["revenue_cagr"] * 100 >= cagr_median) & (latest["profit_margin"] * 100 < margin_median),
            (latest["revenue_cagr"] * 100 < cagr_median) & (latest["profit_margin"] * 100 >= margin_median),
        ],
        ["High Growth / High Margin", "High Growth / Lower Margin", "Lower Growth / High Margin"],
        default="Lower Growth / Lower Margin",
    )

    fig = go.Figure()
    for quadrant, group in latest.groupby("quadrant"):
        fig.add_trace(
            go.Scatter(
                x=group["revenue_cagr"] * 100,
                y=group["profit_margin"] * 100,
                mode="markers+text",
                text=group["ticker"],
                textposition="top center",
                name=quadrant,
                marker={
                    "size": np.clip(group["market_cap"] / latest["market_cap"].max() * 65, 16, 65),
                    "line": {"color": "#FFFFFF", "width": 1.5},
                },
                customdata=np.stack(
                    [
                        group["display_name"],
                        group["revenue"],
                        group["free_cash_flow_margin"] * 100,
                        group["rd_intensity"] * 100,
                    ],
                    axis=-1,
                ),
                hovertemplate=(
                    "<b>%{customdata[0]}</b><br>"
                    "Revenue CAGR: %{x:.1f}%<br>"
                    "Profit Margin: %{y:.1f}%<br>"
                    "Revenue: $%{customdata[1]:,.1f}B<br>"
                    "FCF Margin: %{customdata[2]:.1f}%<br>"
                    "R&D Intensity: %{customdata[3]:.1f}%<extra></extra>"
                ),
            )
        )

    fig.add_vline(x=cagr_median, line_dash="dash", line_color="#64748B")
    fig.add_hline(y=margin_median, line_dash="dash", line_color="#64748B")
    fig.add_annotation(
        x=cagr_median,
        y=latest["profit_margin"].max() * 100,
        text=f"Median CAGR: {cagr_median:.1f}%",
        showarrow=False,
        xanchor="left",
        yanchor="bottom",
        font={"color": "#475569"},
    )
    fig.add_annotation(
        x=latest["revenue_cagr"].max() * 100,
        y=margin_median,
        text=f"Median Margin: {margin_median:.1f}%",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        font={"color": "#475569"},
    )

    fig.update_xaxes(title_text=f"Revenue CAGR %, 2019-{latest_year}")
    fig.update_yaxes(title_text=f"Profit Margin %, {latest_year}")
    _apply_financial_theme(fig, "Growth and Profitability Quadrant Matrix", height=780)
    output_path = PLOTLY_DIR / "growth_profitability_quadrant_matrix.html"
    _write_html(fig, output_path)
    return output_path


def create_margin_decomposition_dashboard(kpis: pd.DataFrame) -> Path:
    """Create an interactive margin decomposition dashboard."""
    latest_year = int(kpis["fiscal_year"].max())
    latest = kpis[kpis["fiscal_year"] == latest_year].sort_values("revenue", ascending=False)

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            f"Revenue to Profit Decomposition, {latest_year}",
            f"Cash Flow Margin vs R&D Intensity, {latest_year}",
        ),
        specs=[[{"type": "bar"}, {"type": "scatter"}]],
        column_widths=[0.58, 0.42],
        horizontal_spacing=0.11,
    )

    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["revenue"],
            name="Revenue",
            marker_color="#CBD5E1",
            hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.1f}B<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["gross_profit"],
            name="Gross Profit",
            marker_color="#2563EB",
            hovertemplate="<b>%{x}</b><br>Gross Profit: $%{y:,.1f}B<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["operating_income"],
            name="Operating Income",
            marker_color="#16A34A",
            hovertemplate="<b>%{x}</b><br>Operating Income: $%{y:,.1f}B<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=latest["display_name"],
            y=latest["net_income"],
            name="Net Income",
            marker_color="#F59E0B",
            hovertemplate="<b>%{x}</b><br>Net Income: $%{y:,.1f}B<extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=latest["rd_intensity"] * 100,
            y=latest["free_cash_flow_margin"] * 100,
            mode="markers+text",
            text=latest["ticker"],
            textposition="top center",
            marker={
                "size": np.clip(latest["revenue"] / latest["revenue"].max() * 60, 16, 60),
                "color": latest["profit_margin"] * 100,
                "colorscale": "Bluered",
                "showscale": True,
                "colorbar": {"title": "Profit %"},
                "line": {"color": "#FFFFFF", "width": 1.5},
            },
            name="FCF vs R&D",
            showlegend=False,
            customdata=np.stack([latest["display_name"], latest["revenue"], latest["net_income"]], axis=-1),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "R&D Intensity: %{x:.1f}%<br>"
                "FCF Margin: %{y:.1f}%<br>"
                "Revenue: $%{customdata[1]:,.1f}B<br>"
                "Net Income: $%{customdata[2]:,.1f}B<extra></extra>"
            ),
        ),
        row=1,
        col=2,
    )

    fig.update_layout(barmode="group")
    fig.update_yaxes(title_text="USD billions", row=1, col=1)
    fig.update_xaxes(tickangle=-30, row=1, col=1)
    fig.update_xaxes(title_text="R&D intensity %", row=1, col=2)
    fig.update_yaxes(title_text="Free cash flow margin %", row=1, col=2)
    _apply_financial_theme(fig, "Revenue Quality and Margin Decomposition", height=760)
    output_path = PLOTLY_DIR / "margin_decomposition_dashboard.html"
    _write_html(fig, output_path)
    return output_path


def create_advanced_plotly_visualizations() -> list[Path]:
    """Generate all advanced Plotly financial visualizations."""
    PLOTLY_DIR.mkdir(parents=True, exist_ok=True)
    kpis = _load_kpis()
    outputs = [
        create_revenue_growth_dashboard(kpis),
        create_profitability_dashboard(kpis),
        create_growth_profitability_matrix(kpis),
        create_margin_decomposition_dashboard(kpis),
    ]
    logger.info("Generated %s advanced Plotly visualizations in %s", len(outputs), PLOTLY_DIR)
    return outputs


if __name__ == "__main__":
    create_advanced_plotly_visualizations()
