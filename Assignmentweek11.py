def provision_server(clients_db, server_tiers, client_name, tier, months):

        if client_name not in clients_db:
            raise KeyError("Client unknown")
        if tier not in server_tiers:
            raise  KeyError("Tier does not exist")
        if type(months) !=  int or int(months) < 1:
            raise ValueError("Contract length invalid")

        monthly_cost = server_tiers[tier]["cost"]
        discount_amount = server_tiers[tier]["discount"]
        client_budget = clients_db[client_name]["budget"]
        total_cost = monthly_cost * months

        if int(months) >= 12:
            total_cost -= discount_amount
        if client_budget < total_cost:
            raise ValueError("Budget exceeded")
        return float(total_cost)

def run_provisioning(clients_db, server_tiers, request_list):
    final_total_valie = 0.0
    errors = 0

    for client_name, tier, months in request_list:
        try:
            cost = provision_server(clients_db, server_tiers, client_name, tier, months)
            final_total_valie += cost
        except (KeyError, ValueError) as e:
            print(f"Provisioning Failed: {e}") 
            errors += 1
    return  { 'contract_value': float(final_total_valie), 'errors_logged': int(errors)}


tiers = {
    "Basic": {"cost": 10.0, "discount": 10.0}, # Discount applies if 12+ months
    "Pro":   {"cost": 50.0, "discount": 50.0}
}

# Format: {ClientName: {"budget": float}}
clients = {
    "StartupCo": {"budget": 200.0},
    "MegaCorp":  {"budget": 1000.0}
}

requests = [
    ("StartupCo", "Basic", 12),  # Valid. Cost: (12*10)-10 = 110. Rem: 90.
    ("StartupCo", "Pro", 5),     # Error: Cost 250 > 90.
    ("MegaCorp", "Ultra", 1),    # Error: Tier does not exist.
    ("GhostLLC", "Basic", 1),    # Error: Client unknown.
    ("MegaCorp", "Pro", 0.5)     # Error: Contract length invalid (type/value).
]

final_report = run_provisioning(clients, tiers, requests)
print(final_report)