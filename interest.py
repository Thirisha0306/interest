def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

if __name__ == "__main__":
    # Test values: principal=1000, rate=5, time=2
    p, r, t = 1000, 5, 2
    
    sim_int = simple_interest(p, r, t)
    print(f"Simple Interest: {sim_int}")

    def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

def total_amount(principal, interest):
    return principal + interest

if __name__ == "__main__":
    p, r, t = 1000, 5, 2

    sim_int = simple_interest(p, r, t)
    print(f"Simple Interest: {sim_int}")

    total = total_amount(p, sim_int)
    print(f"Total Amount: {total}")
