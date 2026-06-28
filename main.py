import json
import argparse
from dotenv import load_dotenv

from scout_agent import ScoutAgent
from finance_manager import FinanceManager
from sporting_director import SportingDirector


def build_report(position: str, play_style: str, budget: str, player_table_file: str | None = None, kaggle_dataset: str | None = None, player_name: str | None = None) -> dict:
    scout = ScoutAgent(player_table_file=player_table_file, kaggle_dataset=kaggle_dataset)
    finance = FinanceManager()
    director = SportingDirector()

    candidates = scout.find_candidates(position, play_style, player_name=player_name)
    candidates_with_budget = finance.estimate_budget(candidates)
    normalized_budget = finance.normalize_budget(budget) or budget
    candidates_with_budget = finance.filter_by_budget(candidates_with_budget, normalized_budget)

    report = director.build_final_report(candidates_with_budget)
    report["budget_limit"] = normalized_budget
    return report


def run_flow(position: str, play_style: str, budget: str, player_table_file: str | None = None, kaggle_dataset: str | None = None):
    report = build_report(position, play_style, budget, player_table_file, kaggle_dataset)
    print("[main] Report generated.\n")
    print(json.dumps(report, indent=2))
    print("\n=== MARKDOWN REPORT ===\n")
    print(SportingDirector().build_markdown(report))


if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser(description="Run the football scout agent flow.")
    parser.add_argument("--position", default="winger", help="Player role or position")
    parser.add_argument("--style", default="fast and technical", help="Play style for the scout search")
    parser.add_argument("--budget", default="$5M", help="Budget limit for the sporting director")
    parser.add_argument("--player-table", default="kl.csv", help="Optional local player table CSV file path to use as data source")
    parser.add_argument("--kaggle-dataset", default=None, help="Optional Kaggle dataset path or dataset ID to use for FIFA player data")
    args = parser.parse_args()
    run_flow(args.position, args.style, args.budget, args.player_table, args.kaggle_dataset)
