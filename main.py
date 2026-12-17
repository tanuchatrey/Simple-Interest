def yearly_simple_interest(principal: float, rate: float, time_years: float) -> tuple[float, float]:
    """Calculate simple interest and total amount on a yearly basis."""
    si = (principal * rate * time_years) / 100
    total_amount = principal + si
    return si, total_amount


def half_yearly_simple_interest(principal: float, rate: float, time_years: float) -> tuple[float, float]:
    """Calculate simple interest and total amount on a half-yearly basis (2 periods/year)."""
    periods = time_years * 2
    si_per_period = (principal * rate * 0.5) / 100
    total_si = si_per_period * periods
    total_amount = principal + total_si
    return total_si, total_amount


def quarterly_simple_interest(principal: float, rate: float, time_years: float) -> tuple[float, float]:
    """Calculate simple interest and total amount on a quarterly basis (4 periods/year)."""
    periods = time_years * 4
    si_per_period = (principal * rate * 0.25) / 100
    total_si = si_per_period * periods
    total_amount = principal + total_si
    return total_si, total_amount


def main() -> None:
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    time_years = float(input("Enter time (in years): "))

    yearly_si, yearly_total = yearly_simple_interest(principal, rate, time_years)
    half_yearly_si, half_yearly_total = half_yearly_simple_interest(principal, rate, time_years)
    quarterly_si, quarterly_total = quarterly_simple_interest(principal, rate, time_years)

    print("\n--- Simple Interest Summary ---")
    print(f"Yearly     -> Interest: {yearly_si:.2f} | Total Amount: {yearly_total:.2f}")
    print(f"Half-Yearly-> Interest: {half_yearly_si:.2f} | Total Amount: {half_yearly_total:.2f}")
    print(f"Quarterly  -> Interest: {quarterly_si:.2f} | Total Amount: {quarterly_total:.2f}")


if __name__ == "__main__":
    main()
