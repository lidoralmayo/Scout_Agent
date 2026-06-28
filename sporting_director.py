from typing import List


class SportingDirector:
    """Sporting Director builds the final report for the coach."""

    def build_final_report(self, candidates: List[dict]) -> dict:
        report_players = [self._build_player_profile(player) for player in candidates]
        return {
            "report_title": "Final Sporting Director Report",
            "summary": "This report shows the best player options, tactical fit, and estimated budget.",
            "players": report_players,
        }

    def _build_player_profile(self, player: dict) -> dict:
        return {
            "name": player.get("name"),
            "age": player.get("age"),
            "position": player.get("position"),
            "current_club": player.get("club"),
            "previous_clubs": player.get("previous_clubs", []),
            "market_value": player.get("estimated_market_value"),
            "salary_expectation": player.get("salary_range"),
            "transfer_fee_estimate": player.get("transfer_fee_estimate"),
            "top_strengths": player.get("top_traits", []),
            "play_style": player.get("play_style"),
            "injury_history": player.get("injury_history", []),
            "tactical_fit": self._build_tactical_fit(player),
            "financial_notes": player.get("budget_notes"),
            "risk_summary": player.get("financial_risk"),
        }

    def _build_tactical_fit(self, player: dict) -> str:
        play_style = player.get("play_style", "balanced")
        strengths = player.get("top_traits", [])
        if strengths:
            fit = f"Player fits a {play_style} team because of {', '.join(strengths[:3])}."
        else:
            fit = f"Player fits a {play_style} team based on the requested play style."
        if "fast" in play_style or "quick" in play_style:
            fit += " This player is good for fast counter attacks."
        return fit

    def build_markdown(self, report: dict) -> str:
        lines = [f"# {report['report_title']}", "", report["summary"], ""]
        for player in report["players"]:
            lines += [
                f"## {player['name']} ({player['position']})",
                f"- Age: {player['age']}",
                f"- Current club: {player['current_club']}",
                f"- Market value: {player['market_value']}",
                f"- Salary expectation: {player['salary_expectation']}",
                f"- Transfer fee estimate: {player['transfer_fee_estimate']}",
                f"- Top strengths: {', '.join(player['top_strengths'])}",
                f"- Tactical fit: {player['tactical_fit']}",
                f"- Risk summary: {player['risk_summary']}",
                f"- Injury history: {', '.join(player['injury_history'])}",
                "",
            ]
        return "\n".join(lines)
