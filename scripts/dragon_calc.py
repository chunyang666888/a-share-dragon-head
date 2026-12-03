#!/usr/bin/env python3
"""Deterministic 8-in-1 calculator for A-share mainboard dragon-head trading (v3.5)."""
import argparse
import json
import sys


def round_price(val: float) -> float:
    return round(val + 1e-9, 2)


def calc_sentiment(args: argparse.Namespace) -> dict:
    s_lu = 5 if args.lu < 30 else (12 if args.lu < 45 else (22 if args.lu <= 95 else 25))
    s_ld = 25 if args.ld <= 3 else (20 if args.ld <= 8 else (12 if args.ld <= 15 else (5 if args.ld < 30 else 0)))
    s_bomb = 20 if args.bomb < 20 else (16 if args.bomb < 30 else (10 if args.bomb < 45 else 4))
    s_promo = 3 if args.promo < 20 else (8 if args.promo < 35 else (13 if args.promo <= 65 else 15))
    s_board = 3 if args.max_board <= 2 else (7 if args.max_board == 3 else (12 if args.max_board <= 5 else 15))
    total = s_lu + s_ld + s_bomb + s_promo + s_board

    if total < 25 or args.ld >= 30:
        stage, pos_cap, advice = "退潮 / 极度冰点期", "0% - 20%", "空仓防守为主, 仅盯1只逆势抗跌穿越活口, 严禁接力中位股"
    elif total > 85 or (args.lu >= 130 and args.promo >= 80):
        stage, pos_cap, advice = "情绪一致高潮预警期", "40% - 60% (只卖不追一致)", "严防次日缩量分歧兑现, 持仓逢一致加速锁利"
    elif total >= 70 and args.bomb >= 45:
        stage, pos_cap, advice = "高潮次日强分歧期", "30% - 50%", "若伴随大盘缩量超1500亿则触发不出手过滤; 否则只做唯一总龙5日线承接"
    elif total >= 45 and args.bomb < 45:
        stage, pos_cap, advice = "主升 / 良性换手期", "50% - 70%", "最佳赚钱窗口, 聚焦表A唯一真龙与三方共振2-3板换手卡位"
    else:
        stage, pos_cap, advice = "弱势分歧 / 筑底试错期", "20% - 30%", "轻仓只做唯一真龙首阴5日线反核低吸或冰点后首只弱转强"

    return {
        "temperature_score": total,
        "stage": stage,
        "position_cap": pos_cap,
        "advice": advice,
        "breakdown": {
            "limit_up_score": s_lu,
            "limit_down_score": s_ld,
            "bomb_rate_score": s_bomb,
            "promotion_score": s_promo,
            "max_board_score": s_board,
        },
    }


def calc_leader_score(args: argparse.Namespace) -> dict:
    veto_reasons = []
    if args.reg_warning:
        veto_reasons.append("存在监管工作函/ST/立案/重大证伪澄清")
    if args.lhasa_dominated:
        veto_reasons.append("龙虎榜拉萨散户席位霸榜派发")
    if veto_reasons:
        return {"symbol": args.symbol, "bucket": "直接淘汰(一票否决)", "score": 0, "reasons": veto_reasons}

    if args.one_word or args.severe_yidong:
        reasons = []
        if args.one_word:
            reasons.append("连续缩量一字无换手(假集中度风险)")
        if args.severe_yidong:
            reasons.append("已触发或逼近严重异常波动红线")
        return {"symbol": args.symbol, "bucket": "表B: 纯情绪风向标(只看不买)", "score": 40, "reasons": reasons}

    if args.mid_tier_follow and not args.is_top_leader and not args.top_board_break:
        return {"symbol": args.symbol, "bucket": "直接淘汰(中位跟风板)", "score": 20, "reasons": ["属于梯队中位跟风补涨"]}

    score = 0
    notes = []
    if args.is_top_leader:
        score += 35
        notes.append("全场主线总龙或最高连板身位(+35)")
    elif args.top_board_break:
        score += 25
        notes.append("最高位首次断板活口(+25)")
    else:
        score += 10
        notes.append("普通前排标的(+10)")

    if 15.0 <= args.turnover <= 45.0:
        score += 20
        notes.append(f"健康充分换手 {args.turnover:.2f}%(+20)")
    elif 3.0 <= args.turnover < 15.0:
        score += 15
        notes.append(f"缩量锁筹换手 {args.turnover:.2f}%(+15)")
    else:
        score += 5
        notes.append(f"换手率 {args.turnover:.2f}% 偏极端(+5)")

    buzz_map = {
        "top": (20, "实战派龙头选手/复盘大V高度共识核心(+20)"),
        "medium": (10, "短线圈层中等认可度(+10)"),
        "low": (0, "实战派复盘几乎未提及(+0)"),
    }
    b_pts, b_note = buzz_map[args.buzz_level]
    score += b_pts
    notes.append(b_note)

    if args.inst_net_buy:
        score += 25
        notes.append("龙虎榜获机构/北向/顶级游资共振净买入(+25)")
    else:
        score += 8
        notes.append("纯游资或无显著大资金共振(+8)")

    if args.sector_assist:
        score += 10
        notes.append("板块梯队联动助攻强(+10)")
    elif args.divergence_day and args.is_top_leader:
        score += 8
        notes.append("主线分歧日豁免: 总龙逆势独活强承接(+8)")
    elif args.lone_wolf:
        score -= 10
        notes.append("非分歧日孤狼无助攻减分(-10)")

    if args.top_board_break and not args.is_top_leader:
        bucket = "表A末位: 最高位断板观察(次日仅看竞价弱转强或5日线反核)"
    elif score >= 75:
        bucket = "表A核心: 实盘唯一真龙(★★★★★/★★★★☆)"
    elif score >= 60:
        bucket = "表A备选: 强分歧承接核心(★★★☆☆)"
    else:
        bucket = "直接淘汰(综合辨识度与合力不足)"

    return {"symbol": args.symbol, "bucket": bucket, "score": score, "notes": notes}


def calc_five_dim_score(args: argparse.Namespace) -> dict:
    s_sent = max(0, min(30, args.sentiment))
    s_stat = max(0, min(25, args.status))
    s_tech = max(0, min(20, args.tech))
    s_chip = max(0, min(15, args.chip))
    s_fund = max(0, min(10, args.fundamental))
    total = s_sent + s_stat + s_tech + s_chip + s_fund
    if total >= 80:
        rating, pos_advice = "强关注(A级核心)", "强周期最高可至 60%-80% 仓位, 严守标准买点与 3%-5% 硬止损"
    elif total >= 60:
        rating, pos_advice = "一般关注(B级观察)", "仓位上限不超过 30%-50%, 必须结合盘中量价与分时承接确认"
    else:
        rating, pos_advice = "不建议操作(放弃)", "风险大于机会, 直接放弃"
    return {
        "symbol": args.symbol,
        "total_score": total,
        "rating": rating,
        "position_advice": pos_advice,
        "dimensions": {
            "market_sentiment_30": s_sent,
            "dragon_status_25": s_stat,
            "technical_pattern_20": s_tech,
            "chip_and_capital_15": s_chip,
            "catalyst_and_cap_10": s_fund,
        },
    }


def calc_position_plan(args: argparse.Namespace) -> dict:
    dd, losses, sent = args.month_dd, args.consec_losses, args.sentiment_score
    if dd >= 10.0:
        return {"account_status": "强制空仓复盘红线", "max_total_position_pct": 0, "max_single_stock_pct": 0, "rule": "单月回撤触及 >=10%, 强制空仓休息 2-3 个交易日"}
    if args.today_big_loss:
        return {"account_status": "单笔大面当日冷却", "max_total_position_pct": 0, "max_single_stock_pct": 0, "rule": "当日已发生单笔大面止损, 强制冷却不开任何新仓"}
    if losses >= 2 or dd >= 5.0:
        base_cap = 50 if sent >= 55 else 30
        max_total = round(base_cap * 0.5)
        return {"account_status": "连续亏损/回撤降仓期", "max_total_position_pct": max_total, "max_single_stock_pct": min(20, max_total), "rule": "连续亏损 >=2 笔或月回撤 >=5%, 仓位强制减半"}
    max_total, max_single = (70, 35) if sent >= 75 else ((50, 25) if sent >= 45 else (25, 15))
    return {"account_status": "正常作战期", "max_total_position_pct": max_total, "max_single_stock_pct": max_single, "rule": "按情绪周期上限分批执行, 单票严禁满仓梭哈"}


def calc_yidong(args: argparse.Namespace) -> dict:
    market_name = "深市主板(基准: 深证A指 399107)" if args.market == "sz" else "沪市主板(基准: 上证A股指数 000002)"
    limit_up = round_price(args.close * 1.10)
    out = {"market": market_name, "current_close": args.close, "next_limit_up": limit_up}
    if args.base10 is not None:
        trigger_10d = round_price(args.base10 * (2.00 + args.idx10 / 100.0))
        cur_dev_10d = round(((args.close / args.base10 - 1.0) * 100.0) - args.idx10, 2)
        lu_dev_10d = round(((limit_up / args.base10 - 1.0) * 100.0) - args.idx10, 2)
        out["window_10d_100pct"] = {
            "base_close": args.base10,
            "index_change_pct": args.idx10,
            "current_deviation_pct": cur_dev_10d,
            "remaining_room_pct": round(100.0 - cur_dev_10d, 2),
            "if_limit_up_deviation_pct": lu_dev_10d,
            "trigger_price": trigger_10d,
            "frontrun_warning_price": round_price(trigger_10d * 0.98),
            "limit_up_triggers_severe": lu_dev_10d >= 100.0,
            "need_yidong_control": lu_dev_10d >= 97.0,
        }
    if args.closes10:
        c_list = [float(x.strip()) for x in args.closes10.split(",") if x.strip()]
        if len(c_list) >= 3:
            out["tx_sliding_countdown"] = [
                {
                    "day": f"T+{offset}",
                    "rolled_base_close": c_list[offset - 1],
                    "est_10d_trigger_price": round_price(c_list[offset - 1] * (2.00 + args.idx10 / 100.0)),
                    "headroom_vs_cur_close_pct": round((round_price(c_list[offset - 1] * (2.00 + args.idx10 / 100.0)) / args.close - 1.0) * 100.0, 2),
                }
                for offset in range(1, min(4, len(c_list)))
            ]
    if args.base30 is not None:
        trigger_30d = round_price(args.base30 * (3.00 + args.idx30 / 100.0))
        cur_dev_30d = round(((args.close / args.base30 - 1.0) * 100.0) - args.idx30, 2)
        lu_dev_30d = round(((limit_up / args.base30 - 1.0) * 100.0) - args.idx30, 2)
        out["window_30d_200pct"] = {
            "base_close": args.base30,
            "index_change_pct": args.idx30,
            "current_deviation_pct": cur_dev_30d,
            "if_limit_up_deviation_pct": lu_dev_30d,
            "trigger_price": trigger_30d,
            "frontrun_warning_price": round_price(trigger_30d * 0.98),
            "limit_up_triggers_severe": lu_dev_30d >= 200.0,
        }
    return out


def calc_levels(args: argparse.Namespace) -> dict:
    c = args.close
    out = {
        "current_close": c,
        "next_limit_up_10pct": round_price(c * 1.10),
        "next_limit_down_neg10pct": round_price(c * 0.90),
        "auction_circuit_breaker_neg5pct": round_price(c * 0.95),
        "mild_dip_neg3pct": round_price(c * 0.97),
        "intraday_plus5pct": round_price(c * 1.05),
        "intraday_plus7pct": round_price(c * 1.07),
    }
    if args.closes5:
        vals = [float(x.strip()) for x in args.closes5.split(",") if x.strip()]
        if len(vals) >= 5:
            last5 = vals[-5:]
            out["ma5"] = {"today": round_price(sum(last5) / 5.0), "next_day_if_flat": round_price((sum(last5[1:]) + c) / 5.0)}
        if len(vals) >= 10:
            last10 = vals[-10:]
            out["ma10"] = {"today": round_price(sum(last10) / 10.0), "next_day_if_flat": round_price((sum(last10[1:]) + c) / 10.0)}
    if args.cost is not None:
        out["position"] = {
            "cost_basis": args.cost,
            "current_pnl_pct": round((c / args.cost - 1.0) * 100.0, 2),
            "drop_to_breakeven_pct": round((args.cost / c - 1.0) * 100.0, 2),
            "remaining_cost_if_sell_half_at_plus5pct": round_price(2 * args.cost - out["intraday_plus5pct"]),
            "remaining_cost_if_sell_half_at_limit_up": round_price(2 * args.cost - out["next_limit_up_10pct"]),
        }
    return out


def calc_auction(args: argparse.Namespace) -> dict:
    open_pct = round((args.open_price / args.prev_close - 1.0) * 100.0, 2)
    vol_ratio_pct = round((args.auction_amt / args.prev_amt) * 100.0, 2) if args.prev_amt > 0 else 0.0
    if open_pct <= -5.0:
        verdict = "触发 -5% 竞价熔断, 直接拉黑当日, 严禁抄底或翘板"
    elif open_pct >= 2.0 and vol_ratio_pct >= 3.0:
        verdict = "标准竞价爆量弱转强(达标), 关注 09:30-09:45 承接与半路/回封"
    elif open_pct >= 2.0 and vol_ratio_pct < 3.0:
        verdict = "缩量虚高开(防量化次日高开秒砸), 绝不盲目追高, 等换手确认"
    elif -5.0 < open_pct < 2.0:
        verdict = "正常分歧开盘, 纳入 09:45-10:30 回踩5日/10日均线缩量企稳观察"
    else:
        verdict = "中性观察"
    return {"open_change_pct": open_pct, "auction_to_prev_turnover_pct": vol_ratio_pct, "verdict": verdict}


def calc_seal(args: argparse.Namespace) -> dict:
    ratio = round(args.seal_amt / args.turnover_amt, 2) if args.turnover_amt > 0 else 0.0
    grade = "极强封单(高溢价预期 +4%~+8%+)" if ratio >= 3.0 else ("健康强封(次日高开溢价概率大 +2%~+5%)" if ratio >= 1.0 else ("中性偏弱封单(次日看竞价强弱决定去留)" if ratio >= 0.5 else "极弱封单/偷袭板警报(次日防平开低走或量化砸盘)"))
    return {"seal_to_turnover_ratio": ratio, "grade": grade}


def main() -> int:
    parser = argparse.ArgumentParser(description="A-share mainboard dragon-head 8-in-1 calculator")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_st = sub.add_parser("sentiment")
    for a, t in [("--lu", int), ("--ld", int), ("--bomb", float), ("--promo", float), ("--max-board", int)]:
        p_st.add_argument(a, type=t, required=True)
    p_ls = sub.add_parser("leader_score")
    p_ls.add_argument("--symbol", type=str, required=True)
    p_ls.add_argument("--turnover", type=float, required=True)
    p_ls.add_argument("--buzz-level", choices=["top", "medium", "low"], default="medium")
    for fl in ["--is-top-leader", "--top-board-break", "--inst-net-buy", "--one-word", "--severe-yidong", "--mid-tier-follow", "--reg-warning", "--lhasa-dominated", "--sector-assist", "--divergence-day", "--lone-wolf"]:
        p_ls.add_argument(fl, action="store_true")
    p_5d = sub.add_parser("five_dim_score")
    p_5d.add_argument("--symbol", type=str, required=True)
    for a in ["--sentiment", "--status", "--tech", "--chip", "--fundamental"]:
        p_5d.add_argument(a, type=int, required=True)
    p_pp = sub.add_parser("position_plan")
    p_pp.add_argument("--month-dd", type=float, default=0.0)
    p_pp.add_argument("--consec-losses", type=int, default=0)
    p_pp.add_argument("--sentiment-score", type=int, default=60)
    p_pp.add_argument("--today-big-loss", action="store_true")
    p_yd = sub.add_parser("yidong")
    p_yd.add_argument("--market", choices=["sh", "sz"], required=True)
    p_yd.add_argument("--close", type=float, required=True)
    p_yd.add_argument("--base10", type=float, default=None)
    p_yd.add_argument("--idx10", type=float, default=0.0)
    p_yd.add_argument("--closes10", type=str, default=None)
    p_yd.add_argument("--base30", type=float, default=None)
    p_yd.add_argument("--idx30", type=float, default=0.0)
    p_lv = sub.add_parser("levels")
    p_lv.add_argument("--close", type=float, required=True)
    p_lv.add_argument("--cost", type=float, default=None)
    p_lv.add_argument("--closes5", type=str, default=None)
    p_au = sub.add_parser("auction")
    for a in ["--prev-close", "--open-price", "--prev-amt", "--auction-amt"]:
        p_au.add_argument(a, type=float, required=True)
    p_sl = sub.add_parser("seal")
    p_sl.add_argument("--seal-amt", type=float, required=True)
    p_sl.add_argument("--turnover-amt", type=float, required=True)
    args = parser.parse_args()
    handlers = {
        "sentiment": calc_sentiment, "leader_score": calc_leader_score, "five_dim_score": calc_five_dim_score,
        "position_plan": calc_position_plan, "yidong": calc_yidong, "levels": calc_levels, "auction": calc_auction, "seal": calc_seal,
    }
    print(json.dumps(handlers[args.cmd](args), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
