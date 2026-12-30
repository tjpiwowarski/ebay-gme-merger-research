"""GameStop / eBay deal model. Reproduces the tables in gme-ebay-merger-analysis.md.

Run: python3 deal_model.py      USD millions and million shares unless noted.
"""
# --- Inputs ---
GME_PX, EBAY_PX = 20.91, 95.34      # closing prices, Dec 30, 2026 (Alpha Vantage)
GME_SH = 504.885                    # GME 10-Q cover, Dec 3, 2026
GME_CASH = 5139.9 + 51.9            # GME 10-Q, Oct 31, 2026: cash + marketable securities
CONV_2030, CONV_2032 = 1100, 1700   # GME 10-Q note 5: principal left after Sept 2026 exchange
CONV_PX_2030 = 29.85                # 2030 notes pricing release
CONV_PX_2032 = 28.91                # 2032 notes pricing release (June 12, 2025)
GME_EBIT = 135.2 + 467.2            # Q4 FY2025 release + nine months FY2026 (10-Q)
STAKE_SH, STAKE_COST = 43.390383, 4386.3  # GME 10-Q note 10
EBAY_SH = 439.0                     # GME 10-Q note 10, as of Oct 23, 2026
EBAY_EBIT = 1903 + (2277 - 1661)    # eBay 9M 2026 + (FY2025 - 9M 2025)
EBAY_DA = 310 + (407 - 208)         # same trailing-12-month method, cash flow statement
EBAY_DEBT, EBAY_CASH = 1599 + 5134, 1166  # eBay 10-Q, Sept 30, 2026
EBAY_INV = 809 + 2171               # same: short-term + long-term investments
OFFER = 125.0                       # May 3, 2026 proposal
MIN_CASH, ATM_NET = 1000, 0.98      # assumptions: cash kept; ATM proceeds after ~2% cost

CONV = CONV_2030 + CONV_2032
CONV_SH = CONV_2030 / CONV_PX_2030 + CONV_2032 / CONV_PX_2032
STAKE = STAKE_SH * EBAY_PX


def per_share(equity_before_notes, shares):
    """Each note series is debt, or converts to shares if that is worth more to holders."""
    notes = [(CONV_2032, CONV_PX_2032), (CONV_2030, CONV_PX_2030)]
    owed = CONV
    v = (equity_before_notes - owed) / shares
    for principal, strike in notes:     # lowest strike first
        if v > strike:
            owed -= principal
            shares += principal / strike
            v = (equity_before_notes - owed) / shares
    return v


def standalone(mult):
    """GME value per share, sum of the parts."""
    return per_share(GME_CASH + STAKE + GME_EBIT * mult, GME_SH)


def merger(issue_px, atm_sh, synergies, mult):
    """Value per share, legacy GME ownership, net debt and leverage at close."""
    half = (EBAY_SH - STAKE_SH) * OFFER / 2
    available = GME_CASH - MIN_CASH + atm_sh * issue_px * ATM_NET
    shares = GME_SH + atm_sh + half / issue_px
    # Deal cash out less cash available; negative would mean cash left over.
    net_debt = (half - available) + EBAY_DEBT - EBAY_CASH - EBAY_INV + CONV - MIN_CASH
    ebit = EBAY_EBIT + GME_EBIT + synergies
    return (per_share(ebit * mult - net_debt + CONV, shares), GME_SH / shares, net_debt,
            net_debt / (ebit + EBAY_DA))


if __name__ == "__main__":
    ev = EBAY_PX * EBAY_SH + EBAY_DEBT - EBAY_CASH - EBAY_INV
    ebay_mult = ev / EBAY_EBIT
    core_now = GME_PX * GME_SH - (GME_CASH - CONV) - STAKE
    print(f"Net cash ${(GME_CASH-CONV)/GME_SH:.2f}/sh, eBay stake ${STAKE/GME_SH:.2f}/sh "
          f"(${STAKE:,.0f}M, {STAKE-STAKE_COST:+,.0f}M vs cost)")
    print(f"eBay EV/operating income {ebay_mult:.1f}x; GME core at market {core_now/GME_EBIT:.1f}x")

    print("\nStandalone value by multiple")
    for m in (10, 12, 15, 18, 20):
        print(f"  {m}x  ${standalone(m):.2f}")

    print("\nMultiple needed for each target")
    for t in (32.50, 33.33, 35.00):
        core = t * (GME_SH + CONV_SH) - GME_CASH - STAKE
        print(f"  ${t:.2f}  core ${core:,.0f}M  {core/GME_EBIT:.1f}x")

    print("\nATM dilution if fair value is $33")
    for n in (200, 600):
        print(f"  {n}M sh", *(f"@${p} ${(GME_SH*33+n*p)/(GME_SH+n):.2f}" for p in (21, 25, 30)))

    # CEO award: first 10% of 171.5M options needs a $20B market cap (and $2B cumulative EBITDA).
    print("\nMarket cap with notes converted (first CEO award hurdle: $20,000M)")
    for t in (32.50, 33.33, 35.00):
        print(f"  ${t:.2f}  ${t * (GME_SH + CONV_SH):,.0f}M")

    print("\nMerger pro forma\n  issue  ATM  savings    15x   17.6x  GME own  net debt  leverage")
    for px in (21, 28):
        for atm in (0, 600):
            for syn in (0, 2000):
                a, own, nd, lev = merger(px, atm, syn, 15)
                b = merger(px, atm, syn, 17.6)[0]
                print(f"  ${px}  {atm:>4}  {syn:>6}  {a:6.2f}  {b:6.2f}  {own:6.0%}  {nd:8,.0f}  {lev:5.1f}x")
