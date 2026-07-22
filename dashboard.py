import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class StockDashboard:
    """Dashboard multi-graphiques pour analyser un actif financier."""

    def __init__(self, csv_path, ticker):
        self.ticker = ticker.upper()
        self.data = pd.read_csv(
            csv_path,
            index_col=0,
            parse_dates=True,
        )
        self.data.index.name = "date"
        self.data["ma20"] = self.data["close"].rolling(window=20).mean()
        self.data["ma50"] = self.data["close"].rolling(window=50).mean()
        self.plot_data = self.data.reset_index()

    def _style(self):
        sns.set_theme(style="whitegrid", palette="deep")

    def plot_close_price(self, ax):     
        sns.lineplot(
            data=self.plot_data,
            x="date",
            y="close",
            ax=ax,
            linewidth=1.5,
        )
        ax.set_title(f"Cours de clôture — {self.ticker}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Prix ($)")

    def plot_volume(self, ax):
        sns.lineplot(
            data=self.plot_data,
            x="date",
            y="volume",
            ax=ax,
            color=sns.color_palette("deep")[1],
            linewidth=1,
        )
        ax.set_title(f"Volume journalier — {self.ticker}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Volume")
        ax.tick_params(axis="x", rotation=45)
        labels = ax.get_xticklabels()
        step = max(1, len(labels) // 8)
        for i, label in enumerate(labels):
            if i % step != 0:
                label.set_visible(False)

    def plot_daily_returns(self, ax):
        sns.lineplot(
            data=self.plot_data,
            x="date",
            y="daily_return",
            ax=ax,
            color=sns.color_palette("deep")[2],
            linewidth=1,
        )
        ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
        ax.set_title(f"Rendements quotidiens — {self.ticker}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Rendement (%)")
        ax.yaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"{x * 100:.1f}%")
        )

    def plot_returns_distribution(self, ax):
        sns.histplot(
            data=self.data,
            x="daily_return",
            kde=True,
            ax=ax,
            bins=30,
            color=sns.color_palette("deep")[3],
        )
        ax.set_title(f"Distribution des rendements — {self.ticker}")
        ax.set_xlabel("Rendement quotidien")
        ax.set_ylabel("Fréquence")
        ax.xaxis.set_major_formatter(
            plt.FuncFormatter(lambda x, _: f"{x * 100:.1f}%")
        )

    def plot_daily_range(self, ax):
        sns.lineplot(
            data=self.plot_data,
            x="date",
            y="range",
            ax=ax,
            color=sns.color_palette("deep")[4],
            linewidth=1,
        )
        ax.set_title(f"Amplitude journalière (High − Low) — {self.ticker}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Amplitude ($)")

    def plot_moving_averages(self, ax):
        ma_data = self.plot_data.dropna(subset=["ma20", "ma50"])
        sns.lineplot(
            data=ma_data,
            x="date",
            y="close",
            ax=ax,
            label="Clôture",
            linewidth=1.5,
        )
        sns.lineplot(
            data=ma_data,
            x="date",
            y="ma20",
            ax=ax,
            label="MA 20 jours",
            linewidth=1.2,
            linestyle="--",
        )
        sns.lineplot(
            data=ma_data,
            x="date",
            y="ma50",
            ax=ax,
            label="MA 50 jours",
            linewidth=1.2,
            linestyle=":",
        )
        ax.set_title(f"Moyennes mobiles — {self.ticker}")
        ax.set_xlabel("Date")
        ax.set_ylabel("Prix ($)")
        ax.legend(loc="upper left", fontsize=8)

    def show(self):
        """Affiche le dashboard complet avec 6 graphiques."""
        self._style()
        fig, axes = plt.subplots(3, 2, figsize=(14, 12))
        fig.suptitle(
            f"Dashboard financier — {self.ticker}",
            fontsize=16,
            fontweight="bold",
            y=0.98,
        )

        self.plot_close_price(axes[0, 0])
        self.plot_volume(axes[0, 1])
        self.plot_daily_returns(axes[1, 0])
        self.plot_returns_distribution(axes[1, 1])
        self.plot_daily_range(axes[2, 0])
        self.plot_moving_averages(axes[2, 1])

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.show()
