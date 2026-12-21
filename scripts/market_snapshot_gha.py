#!/usr/bin/env python3
"""
A-Share Free Multi-Source Market Snapshot (v7.1)
Zero-cost, token-free real-time quote & breadth collector for GitHub Actions / local PC.
Primary: Tencent Finance (qt.gtimg.cn) -> Fallback: Sina Finance (hq.sinajs.cn)
Optional: AKShare full-market limit-up / breadth scan when installed.

Usage:
  python3 market_snapshot_gha.py --watchlist 002086,000572,603316,002045,600376,002467,002268 --out snapshots/latest_snapshot.md
"""

import argparse
import datetime
import os
import re
import urllib.request
from typing import Dict, List, Optional

TZ_BJT = datetime.timezone(datetime.timedelta(hours=8))
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://finance.sina.com.cn/",
}

DEFAULT_INDICES = ["sh000001", "sz399001", "sz399006", "sh000688"]
DEFAULT_WATCHLIST = [
    "002086",  # 东方海洋
    "000572",  # 海马汽车
    "603316",  # 诚邦股份
    "002045",  # 国光电器
    "600376",  # 首开股份
    "002467",  # 二六三
    "002268",  # 电科网安
]


def to_prefixed(code: str) -> str:
    c = code.strip().lower()
    if c.startswith(("sh", "sz")):
        return c
    if c.startswith(("6", "9")):
        return f"sh{c}"
    return f"sz{c}"


def fetch_tencent(symbols: List[str]) -> Dict[str, dict]:
    """Primary free quote source: Tencent Finance (no CAPTCHA, includes turnover & amount)."""
    url = f"https://qt.gtimg.cn/q={','.join(symbols)}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=10) as resp:
        raw = resp.read().decode("gbk", errors="ignore")

    out: Dict[str, dict] = {}
    for line in raw.strip().splitlines():
        m = re.match(r'v_(\w+)="(.*)";?', line.strip())
        if not m:
            continue
        sym, body = m.group(1), m.group(2)
        parts = body.split("~")
        if len(parts) < 40 or not parts[1]:
            continue
        try:
            price = float(parts[3])
            prev_close = float(parts[4])
            open_px = float(parts[5])
            pct = float(parts[32])
            high = float(parts[33])
            low = float(parts[34])
            amount_wan = float(parts[37]) if parts[37] else 0.0  # 万元
            turnover = float(parts[38]) if parts[38] else 0.0
            out[sym] = {
                "symbol": sym,
                "code": parts[2],
                "name": parts[1],
                "price": price,
                "prev_close": prev_close,
                "open": open_px,
                "high": high,
                "low": low,
                "pct": pct,
                "amount_yi": round(amount_wan / 10000.0, 2),
                "turnover": turnover,
                "source": "tencent",
            }
        except ValueError:
            continue
    return out


def fetch_sina(symbols: List[str]) -> Dict[str, dict]:
    """Fallback free quote source: Sina Finance."""
    url = f"https://hq.sinajs.cn/list={','.join(symbols)}"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=10) as resp:
        raw = resp.read().decode("gbk", errors="ignore")

    out: Dict[str, dict] = {}
    for line in raw.strip().splitlines():
        m = re.match(r'var hq_str_(\w+)="(.*)";?', line.strip())
        if not m:
            continue
        sym, body = m.group(1), m.group(2)
        parts = body.split(",")
        if len(parts) < 10 or not parts[0]:
            continue
        try:
            name = parts[0]
            open_px = float(parts[1])
            prev_close = float(parts[2])
            price = float(parts[3])
            high = float(parts[4])
            low = float(parts[5])
            amount_yuan = float(parts[9])
            pct = round((price - prev_close) / prev_close * 100, 2) if prev_close > 0 else 0.0
            out[sym] = {
                "symbol": sym,
                "code": sym[2:],
                "name": name,
                "price": price,
                "prev_close": prev_close,
                "open": open_px,
                "high": high,
                "low": low,
                "pct": pct,
                "amount_yi": round(amount_yuan / 1e8, 2),
                "turnover": None,
                "source": "sina",
            }
        except ValueError:
            continue
    return out


def fetch_quotes_with_fallback(symbols: List[str]) -> Dict[str, dict]:
    try:
        data = fetch_tencent(symbols)
        if data:
            return data
    except Exception:
        pass
    return fetch_sina(symbols)


def fetch_mainboard_breadth_akshare() -> Optional[dict]:
    """Optional full-market SH/SZ mainboard breadth + top gainers & high-turnover crowding scan."""
    try:
        import akshare as ak  # type: ignore

        df = ak.stock_zh_a_spot_em()
        if df is None or df.empty:
            return None
        df = df.dropna(subset=["最新价", "涨跌幅"])
        up_cnt = int((df["涨跌幅"] > 0).sum())
        down_cnt = int((df["涨跌幅"] < 0).sum())
        total_amt_yi = round(float(df["成交额"].fillna(0).sum()) / 1e8, 1)

        # SH/SZ Mainboard non-ST filter (60 / 00 prefixes)
        mb = df[
            df["代码"].str.startswith(("60", "00"))
            & ~df["名称"].str.contains("ST|退", case=False, na=False)
        ].copy()
        lu_mb = mb[mb["涨跌幅"] >= 9.8].sort_values("成交额", ascending=False)
        ld_mb = mb[mb["涨跌幅"] <= -9.8].sort_values("成交额", ascending=False)
        crowded = mb[(mb["换手率"] >= 25.0) & (mb["涨跌幅"].between(-5.0, 5.0))].sort_values(
            "成交额", ascending=False
        )
        return {
            "up": up_cnt,
            "down": down_cnt,
            "total_amt_yi": total_amt_yi,
            "mb_lu_cnt": len(lu_mb),
            "mb_ld_cnt": len(ld_mb),
            "top_lu": lu_mb.head(15)[["代码", "名称", "最新价", "涨跌幅", "换手率", "成交额"]].to_dict("records"),
            "crowded": crowded.head(8)[["代码", "名称", "最新价", "涨跌幅", "换手率", "成交额"]].to_dict("records"),
        }
    except Exception:
        return None


def render_markdown(
    indices: Dict[str, dict],
    watch: Dict[str, dict],
    breadth: Optional[dict],
    now_bjt: datetime.datetime,
) -> str:
    lines: List[str] = [
        f"# A股实时盘口与主板快照（{now_bjt.strftime('%Y-%m-%d %H:%M:%S')} BJT）",
        "",
        "## 1. 大盘指数",
        "| 指数 | 现价 | 涨跌幅 | 成交额(亿) | 来源 |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for sym in DEFAULT_INDICES:
        q = indices.get(sym)
        if q:
            lines.append(
                f"| {q['name']} (`{q['code']}`) | {q['price']:.2f} | {q['pct']:+.2f}% | {q['amount_yi']:.2f} | {q['source']} |"
            )

    if breadth:
        gate = "🔴 普跌红灯（>3800跌，禁接力）" if breadth["down"] > 3800 else "🟢 广度正常"
        lines += [
            "",
            "## 2. 全市场广度与主板情绪",
            f"- 涨跌家数：**上涨 `{breadth['up']}` / 下跌 `{breadth['down']}`** | 两市成交：**`{breadth['total_amt_yi']}` 亿** | 门控：{gate}",
            f"- 沪深主板非ST：**涨停 `{breadth['mb_lu_cnt']}` 家 / 跌停 `{breadth['mb_ld_cnt']}` 家**",
        ]

    lines += [
        "",
        "## 3. 自选核心与持仓实时盘口",
        "| 股票 | 现价 | 涨跌幅 | 成交额(亿) | 换手率 | 今开 / 最高 / 最低 | 熔断(-5%) | 禁追(+7%) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for q in watch.values():
        tr = f"{q['turnover']:.2f}%" if q["turnover"] is not None else "—"
        breaker = round(q["prev_close"] * 0.95, 2)
        no_chase = round(q["prev_close"] * 1.07, 2)
        flag = " 🚨破熔断" if q["pct"] <= -5.0 else (" ⚠️超+7%" if q["pct"] >= 7.0 else "")
        lines.append(
            f"| {q['name']} (`{q['code']}`){flag} | **{q['price']:.2f}** | **{q['pct']:+.2f}%** | {q['amount_yi']:.2f} | {tr} | {q['open']:.2f} / {q['high']:.2f} / {q['low']:.2f} | {breaker:.2f} | {no_chase:.2f} |"
        )

    if breadth and breadth["top_lu"]:
        lines += [
            "",
            "## 4. 沪深主板涨停成交 TOP15（Layer 1 宽扫）",
            "| 代码 | 名称 | 现价 | 涨跌幅 | 换手率 | 成交额(亿) |",
            "| :---: | :--- | :---: | :---: | :---: | :---: |",
        ]
        for r in breadth["top_lu"]:
            lines.append(
                f"| `{r['代码']}` | {r['名称']} | {r['最新价']:.2f} | {r['涨跌幅']:+.2f}% | {r['换手率']:.2f}% | {r['成交额']/1e8:.2f} |"
            )

    if breadth and breadth["crowded"]:
        lines += [
            "",
            "## 5. 高换手滞涨拥挤排雷（换手≥25% 且涨跌幅在 ±5% 内）",
            "| 代码 | 名称 | 现价 | 涨跌幅 | 换手率 | 成交额(亿) |",
            "| :---: | :--- | :---: | :---: | :---: | :---: |",
        ]
        for r in breadth["crowded"]:
            lines.append(
                f"| `{r['代码']}` | {r['名称']} | {r['最新价']:.2f} | {r['涨跌幅']:+.2f}% | {r['换手率']:.2f}% | {r['成交额']/1e8:.2f} |"
            )

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Free A-share market snapshot collector")
    parser.add_argument(
        "--watchlist",
        default=os.environ.get("WATCHLIST", ",".join(DEFAULT_WATCHLIST)),
        help="Comma-separated 6-digit A-share codes",
    )
    parser.add_argument("--out", default="snapshots/latest_snapshot.md", help="Output markdown path")
    parser.add_argument("--no-akshare", action="store_true", help="Skip full-market AKShare scan")
    args = parser.parse_args()

    now_bjt = datetime.datetime.now(TZ_BJT)
    watch_syms = [to_prefixed(c) for c in args.watchlist.split(",") if c.strip()]

    indices = fetch_quotes_with_fallback(DEFAULT_INDICES)
    watch = fetch_quotes_with_fallback(watch_syms)
    breadth = None if args.no_akshare else fetch_mainboard_breadth_akshare()

    md = render_markdown(indices, watch, breadth, now_bjt)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Saved snapshot to {args.out} at {now_bjt.isoformat()}")


if __name__ == "__main__":
    main()
