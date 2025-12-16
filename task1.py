import pulp
import colorama
colorama.init(autoreset=True)

def maximize_drinks_production(verbose=False) -> dict[str, int]:
    '''Specific case solving for lemonade and fruit juice production maximization.'''
    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)
    lemonade = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
    fruit_juice = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')

    model += lemonade + fruit_juice, "Total_Production"

    model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"
    model += 1 * lemonade <= 50, "Sugar_Constraint"
    model += 1 * lemonade <= 30, "Lemon_Juice_Constraint"
    model += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"

    model.solve(pulp.PULP_CBC_CMD(msg=verbose))

    if model.status != pulp.LpStatusOptimal:
        raise ValueError("No optimal solution found.")

    return {
        "Lemonade": lemonade.varValue,
        "Fruit_Juice": fruit_juice.varValue
    }

def maximize_production(produc_names: list[str], product_costs: dict[str, int],
                        resource_requirements: dict[str, dict[str, int]], resource_limits: dict[str, int], verbose=False) -> dict[str, int]:
    '''Generic production maximization model.'''
    model = pulp.LpProblem("Maximize_Profit", pulp.LpMaximize)
    variables = dict[str, pulp.LpVariable]()
    for name in produc_names:
        variables[name] = pulp.LpVariable(name, lowBound=0, cat='Integer')

    model += sum(variables[product] * product_costs[product] for product in produc_names), "Total_Products"

    def resource_constraint_fn(resource: str):
        return sum(variables[product] * requirements[resource] 
                   for product, requirements in resource_requirements.items() 
                   if resource in requirements)

    for resouce, limit in resource_limits.items():
        model += resource_constraint_fn(resouce) <= limit, f"Resource_Constraint_{resouce}"

    model.solve(pulp.PULP_CBC_CMD(msg=verbose))

    if model.status != pulp.LpStatusOptimal:
        raise ValueError("No optimal solution found.")

    return {name: variables[name].varValue for name in produc_names}

if __name__ == "__main__":
    style = {
        "title": colorama.Style.RESET_ALL + colorama.Fore.WHITE,
        "info": colorama.Style.RESET_ALL + colorama.Fore.CYAN,
        "obj_name": colorama.Style.DIM + colorama.Fore.CYAN,
        "result_value": colorama.Style.RESET_ALL + colorama.Fore.GREEN,
        "error": colorama.Style.RESET_ALL + colorama.Fore.RED,
        "warning": colorama.Style.DIM + colorama.Fore.LIGHTYELLOW_EX,
        "input": colorama.Style.RESET_ALL + colorama.Fore.MAGENTA
    }

    def print_parameters(name: str, value: any):
        print(style["obj_name"] + name + ": " + style["input"] + str(value))

    def print_result(name: str, value: any):
        print(style["obj_name"] + name + ": " + style["result_value"] + str(value))

    def print_section_title(title: str):
        print(style["title"] + "\n" + title)

    def print_section_info(info: str, highlight: bool = False):
        if highlight:
            print(style["warning"] + info)
        else:
            print(style["info"] + info)

    def print_error(error: str):
        print(style["error"] + error)

    # Specific solution test
    result = maximize_drinks_production()
    print_result("Specific model production plan", result)
    # Generic solution test
    product_names = ["Lemonade", "Fruit_Juice"]
    product_costs = {
        "Lemonade": 1,
        "Fruit_Juice": 1
    }
    resource_requirements = {
        "Lemonade": {
            "Water": 2,
            "Sugar": 1,
            "Lemon_Juice": 1
        },
        "Fruit_Juice": {
            "Water": 1,
            "Fruit_Puree": 2
        }
    }
    resource_limits = {
        "Water": 100,
        "Sugar": 50,
        "Lemon_Juice": 30,
        "Fruit_Puree": 40
    }
    result_generic = maximize_production(product_names, product_costs, resource_requirements, resource_limits)
    print_result("Generic model production plan", result_generic)

    if result == result_generic:
        print_section_info("Results match.")
    else:
        print_error("The specific and generic model results do not match!")

    print_section_title("Test case with updated product costs")
    product_costs["Fruit_Juice"] = 1000 # High cost for fruit juice to test maximization
    print_parameters("Updated product costs", product_costs)
    result_generic_cost_test = maximize_production(product_names, product_costs, resource_requirements, resource_limits)
    print_result("Generic model production plan with updated costs", result_generic_cost_test)

    # Explaining results
    print_section_info("\nResults are not changing with updated product costs because current constraints pin the solution at fixed upper bounds, " \
    "so changing the costs cannot move the optimum and always leads to a same solution: 30 & 20, " \
    "Constraints imply lemon juice LJ to be ≤ 30, and fruit puree FP ≤ 20, because the shared water bound 2L+F≤100 is slack at 2*30+20=80. " \
    "With all unit profits positive, the maximizer simply takes L=30, F=20 regardless of costs.")

    # Additional test with different constraints
    print_section_title("Test case with different resource constraints")
    print_section_info("Tighten a shared resource so there is a trade-off, then high-priced items will be favored.")
    resource_limits["Water"] = 60  # Tighten water constraint
    print_parameters("Updated resource limits", resource_limits)
    result_generic_new = maximize_production(product_names, product_costs, resource_requirements, resource_limits)
    print_result("Generic model production plan with new constraints", result_generic_new)

    # Additional test with different costs
    product_costs["Lemonade"] = 2 * product_costs["Fruit_Juice"]
    print_section_info("Switch products favorability by changing costs.")
    print_parameters("New costs", product_costs)
    result_generic_new = maximize_production(product_names, product_costs, resource_requirements, resource_limits)
    print_result("Generic model production plan with new costs", result_generic_new)

