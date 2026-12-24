#!/usr/bin/env python3
"""Verify every worked calculation in README.md against exact formulas."""
from decimal import Decimal as D, ROUND_HALF_UP


def r2(val: D) -> D:
    return val.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def verify_cleaning_bid() -> None:
    sqft, rate, wage, burden, supplies, margin, visits = (
        D("2000"), D("600"), D("18"), D("18"), D("15"), D("35"), D("4")
    )
    hours = sqft / rate
    burdened = wage * (D("1") + burden / D("100"))
    direct = hours * burdened + supplies
    bid = direct / (D("1") - margin / D("100"))
    profit = bid - direct
    assert r2(burdened) == D("21.24")
    assert r2(direct) == D("85.80")
    assert r2(bid) == D("132.00")
    assert r2(profit) == D("46.20")
    assert r2(bid * visits) == D("528.00")


def verify_lawn_route_payback() -> None:
    routes, crew, mins, days, wage, miles, cpm, sw = (
        D("2"), D("2"), D("20"), D("21"), D("18.82"), D("8"), D("0.70"), D("100")
    )
    truck_hrs = routes * (mins / D("60")) * days
    crew_hrs = truck_hrs * crew
    labor_val = crew_hrs * wage
    total_miles = routes * miles * days
    fuel_val = total_miles * cpm
    net = labor_val + fuel_val - sw
    assert truck_hrs == D("14")
    assert crew_hrs == D("28")
    assert r2(labor_val) == D("526.96")
    assert total_miles == D("336")
    assert r2(fuel_val) == D("235.20")
    assert r2(net) == D("662.16")


def verify_payment_fees() -> None:
    visits, ticket = D("110"), D("217.91")
    card_29 = r2(visits * (ticket * D("0.029") + D("0.30")))
    card_349 = r2(visits * (ticket * D("0.0349")))
    ach_1 = r2(visits * (ticket * D("0.01")))
    quarter_save = r2((card_29 - ach_1) * D("0.25"))
    assert card_29 == D("728.13")
    assert card_349 == D("836.56")
    assert ach_1 == D("239.70")
    assert quarter_save == D("122.11")


if __name__ == "__main__":
    verify_cleaning_bid()
    verify_lawn_route_payback()
    verify_payment_fees()
    print("ALL_FORMULAS_VERIFIED_OK")
