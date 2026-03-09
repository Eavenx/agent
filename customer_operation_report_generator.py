import datetime

def generate_customer_operation_report(customers):
    report = []
    report.append(f"Report Generated on: {datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC")
    report.append("Customer Operation Report:\n")

    for customer in customers:
        health = analyze_customer_health(customer)
        efficiency = analyze_operational_efficiency(customer)
        growth_potential = analyze_growth_potential(customer)
        execution_power = analyze_team_execution_power(customer)

        report.append(f"Customer: {customer['name']}\n")
        report.append(f"Health: {health}\n")
        report.append(f"Operational Efficiency: {efficiency}\n")
        report.append(f"Growth Potential: {growth_potential}\n")
        report.append(f"Team Execution Power: {execution_power}\n")
        report.append("---\n")

    return '\n'.join(report)


def analyze_customer_health(customer):
    # Placeholder for health analysis logic
    return "Healthy" if customer['health'] >= 75 else "Unhealthy"

def analyze_operational_efficiency(customer):
    # Placeholder for efficiency analysis logic
    return customer['efficiency']

def analyze_growth_potential(customer):
    # Placeholder for growth potential analysis logic
    return customer['growth']

def analyze_team_execution_power(customer):
    # Placeholder for execution power analysis logic
    return customer['team_execution_score']

# Sample data structure for customers
# customers = [{'name': 'Customer A', 'health': 80, 'efficiency': 90, 'growth': 70, 'team_execution_score': 85}, ...]