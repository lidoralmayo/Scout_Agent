
import re
from typing import List

class FinanceManager:
    def estimate_budget(self, candidates: List[dict]) -> List[dict]:
        for player in candidates:
            player["estimated_market_value"] = player["market_value"]
            player["salary_range"] = player.get("wage") or "Unknown"
            player["transfer_fee_estimate"] = player.get("release_clause") or "N/A"
            player["financial_risk"] = "Based strictly on raw data"
            player["budget_notes"] = f"Market Value: {player.get('market_value', 'Unknown')}"
        return candidates

    def normalize_budget(self, budget: str | None) -> str | None:
        return budget

    def filter_by_budget(self, candidates: List[dict], budget: str) -> List[dict]:
        budget_num = self._parse_millions(budget)
        if not budget_num:
            return candidates[:10]
        
        valid = []
        for p in candidates:
            val = self._parse_millions(p.get("market_value"))
            if val and val <= budget_num:
                valid.append(p)
        
        valid.sort(key=lambda x: self._parse_millions(x.get("market_value")) or 0, reverse=True)
        return valid[:10]

    def _parse_millions(self, text) -> float | None:
        if not text: return None
        cleaned = re.sub(r'[^0-9\.MKmk]', '', str(text)).upper()
        match = re.search(r"(\d+(?:\.\d+)?)\s*(M|K|B)", cleaned)
        if match:
            amt = float(match.group(1))
            suf = match.group(2)
            if suf == 'K': return amt / 1000.0
            if suf == 'B': return amt * 1000.0
            return amt
        try:
            num = float(cleaned)
            if num > 1000000: return num / 1000000.0
            return num
        except Exception:
            return None