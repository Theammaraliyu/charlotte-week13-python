
from pathlib import Path
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def create_dashboard(input_file, output_dir):

    retail = pd.read_csv(input_file, parse_dates=['date'])

    daily = retail.groupby('date', as_index=False).agg(
        revenue_usd=('revenue_usd', 'sum'),
        orders=('orders', 'sum')
    )

    fig, axes = plt.subplots(
        2, 1,
        figsize=(10, 7),
        layout='constrained'
    )

    sns.lineplot(
        data=daily,
        x='date',
        y='revenue_usd',
        ax=axes[0]
    )

    axes[0].set(
        title='Daily Total Revenue',
        xlabel='Date',
        ylabel='Revenue (USD)'
    )

    sns.lineplot(
        data=daily,
        x='date',
        y='orders',
        ax=axes[1]
    )

    axes[1].set(
        title='Daily Orders Over Time',
        xlabel='Date',
        ylabel='Total Orders'
    )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig.savefig(output_dir / 'dashboard.png', dpi=300)
    fig.savefig(output_dir / 'dashboard.pdf')

    print("Dashboard PNG and PDF saved successfully.")

    plt.show()
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('--input', required=True)
    parser.add_argument('--out', required=True)

    args = parser.parse_args()

    create_dashboard(args.input, args.out)
