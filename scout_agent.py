import re
from dataclasses import dataclass, asdict
from typing import List
import pandas as pd

@dataclass
class Candidate:
    name: str
    age: int
    position: str
    club: str
    league: str
    previous_clubs: List[str]
    play_style: str
    last_season_stats: dict
    top_traits: List[str]
    injury_history: List[str]
    source_references: List[str]
    # אלו השדות שהיו חסרים וגרמו לשגיאה:
    market_value: str | None = None
    wage: str | None = None
    release_clause: str | None = None
    performance_rating: float = 0.0
    average_rating: float = 0.0

class ScoutAgent:
    def __init__(self, player_table_file: str | None = None, kaggle_dataset: str | None = None):
        self.player_table_file = player_table_file or "kl.csv"

    def find_candidates(self, position: str, play_style: str, player_name: str | None = None) -> List[dict]:
        print(f"[ScoutAgent] Searching for {player_name or position} in CSV...")
        players = self._fetch_player_table_file(position, play_style, player_name)
        print(f"[ScoutAgent] Found {len(players)} players.")
        return [asdict(Candidate(**p)) for p in players]

    def _get_col(self, row_dict, possible_names):
        # חיפוש מדויק
        for name in possible_names:
            if name in row_dict:
                return row_dict[name]
                
        # חיפוש חכם שמתעלם מרווחים ותווים נסתרים בשמות העמודות
        for key in row_dict.keys():
            clean_key = str(key).replace('_', '').replace(' ', '').strip()
            for name in possible_names:
                clean_name = str(name).replace('_', '').replace(' ', '').strip()
                if clean_name and clean_name in clean_key:
                    return row_dict[key]
        return None

    def _fetch_player_table_file(self, position: str, play_style: str, player_name: str | None = None) -> List[dict]:
        try:
            try:
                df = pd.read_csv(self.player_table_file, encoding='utf-8-sig', on_bad_lines='skip')
            except Exception:
                df = pd.read_csv(self.player_table_file, encoding='latin-1', on_bad_lines='skip')
            
            # הפיכת כל העמודות לאותיות קטנות ללא רווחים, כדי למנוע קריסות
            df.columns = [str(c).strip().lower() for c in df.columns]
            
            players = []
            for _, row in df.iterrows():
                row_dict = dict(row)
                
                pos = str(self._get_col(row_dict, ["position", "pos", "player_positions"]) or "")
                name = str(self._get_col(row_dict, ["name", "player", "short_name"]) or "")
                
                if not name or name == "nan":
                    continue
                    
                if player_name and player_name.lower() not in name.lower():
                    continue
                elif not player_name and not self._position_matches(position, pos):
                    continue

                age = self._get_col(row_dict, ["age"])
                try:
                    age = int(age)
                except Exception:
                    age = 24
                    
                players.append({
                    "name": name,
                    "age": age,
                    "position": pos.upper(),
                    "club": str(self._get_col(row_dict, ["club", "squad", "team"]) or "Unknown"),
                    "league": "Unknown",
                    "previous_clubs": [],
                    "play_style": play_style,
                    "last_season_stats": {},
                    "market_value": self._extract_money(row_dict, ["value", "value_eur"]),
                    "wage": self._extract_money(row_dict, ["wage", "wage_eur"]),
                    "release_clause": self._extract_money(row_dict, ["release clause", "release_clause", "release_clause_eur", "release clause eur"]),
                    "top_traits": [],
                    "injury_history": [],
                    "source_references": ["kl.csv"],
                    "performance_rating": float(self._get_col(row_dict, ["overall"]) or 0),
                    "average_rating": 0
                })
            
            # מיון לפי רייטינג והחזרת כמות גדולה לסינון תקציב
            players.sort(key=lambda p: p["performance_rating"], reverse=True)
            return players[:200]
            
        except Exception as e:
            print(f"Error reading CSV: {e}")
            return []

    def _extract_money(self, row_dict, possible_names) -> str | None:
        val = str(self._get_col(row_dict, possible_names) or "")
        if val.lower() == "nan" or not val.strip():
            return None
            
        cleaned = re.sub(r'[^0-9\.MKmk]', '', val).upper()
        if not cleaned: 
            return None
        
        amt_millions = None
        match = re.search(r"(\d+(?:\.\d+)?)\s*(B|M|K)\b", cleaned)
        if match:
            num = float(match.group(1))
            suf = match.group(2)
            if suf == 'K': amt_millions = num / 1000.0
            elif suf == 'B': amt_millions = num * 1000.0
            else: amt_millions = num
        else:
            try:
                num = float(cleaned)
                if num > 1000000: amt_millions = num / 1000000.0
                elif num > 0: amt_millions = num
            except Exception:
                pass

        if amt_millions is not None:
            # 1. טיפול ספציפי במשכורות (Wage) - הכפלה ב-4 לשכר חודשי
            if "wage" in possible_names or "wage_eur" in possible_names:
                monthly = amt_millions * 4
                if monthly >= 1.0:
                    return f"~${monthly:.1f}M per month"
                else:
                    return f"~${int(monthly * 1000000):,} per month"
            
            # 2. טיפול בשווי שחקן / סעיף שחרור
            else:
                if amt_millions < 1.0 and amt_millions > 0:
                    return f"${int(amt_millions * 1000)}K"  # מציג שחקנים זולים ב-K
                return f"${amt_millions:.1f}M"
                
        return None

    def _position_matches(self, query: str, pos: str) -> bool:
        q = query.lower()
        p = pos.upper()
        
        # תוספת לשוערים: אם המילה מכילה goal, keeper או gk - חפש "GK"
        if "goal" in q or "keeper" in q or "gk" in q: 
            return "GK" in p
            
        if "wing" in q: return bool(set(["LW", "RW", "LM", "RM"]) & set(p.split()))
        if "strik" in q: return "ST" in p or "CF" in p or "LS" in p or "RS" in p
        if "def" in q: return "CB" in p or "LB" in p or "RB" in p
        if "mid" in q: return "CM" in p or "CDM" in p or "CAM" in p
        
        return q.upper() in p