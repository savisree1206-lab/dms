# employee_hierarchy.py
import networkx as nx
import matplotlib.pyplot as plt

def create_hasse_diagram():
    """
    Create and display a Hasse diagram for the employee hierarchy
    """
    # Define the hierarchy
    employees = ['Intern', 'Developer', 'Team Lead', 'Manager', 'Director']
    relations = [
        ('Intern', 'Developer'),
        ('Developer', 'Team Lead'),
        ('Team Lead', 'Manager'),
        ('Manager', 'Director')
    ]
    
    print("POSET REPRESENTATION:")
    print("=" * 30)
    print(f"Set: {employees}")
    print("Partial Order Relation: 'is subordinate to'")
    print("Cover Relations:")
    for relation in relations:
        print(f"  {relation[0]} → {relation[1]}")
    print()
    
    # Create a directed graph
    G = nx.DiGraph()
    G.add_nodes_from(employees)
    G.add_edges_from(relations)
    
    # Create the plot
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Position nodes hierarchically
    pos = {}
    levels = {
        'Intern': 0,
        'Developer': 1,
        'Team Lead': 2,
        'Manager': 3,
        'Director': 4
    }
    
    for node in G.nodes():
        pos[node] = (0, levels[node])
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                          node_size=3000, alpha=0.8, 
                          edgecolors='darkblue', linewidths=2)
    
    # Draw edges (upwards pointing)
    nx.draw_networkx_edges(G, pos, edge_color='red', 
                          arrows=True, arrowsize=25, 
                          arrowstyle='->', connectionstyle='arc3,rad=0.1',
                          width=2)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    
    # Customize the plot
    ax.set_title('Employee Hierarchy Hasse Diagram\n(Partially Ordered Set)', 
                fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks([])
    ax.set_yticks([])
    
    # Remove axes borders
    for spine in ax.spines.values():
        spine.set_visible(False)
    
    # Add grid for better visualization
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.show()
    
    return G, employees, relations

def analyze_lattice_properties(G, employees, relations):
    """
    Analyze whether the hierarchy forms a lattice and its properties
    """
    print("\n" + "="*60)
    print("LATTICE PROPERTIES ANALYSIS")
    print("="*60)
    
    nodes = list(G.nodes())
    
    # Check for least upper bound (join) existence
    print("\n1. LEAST UPPER BOUND (Join) Analysis:")
    print("-" * 40)
    
    test_pairs = [
        ('Intern', 'Developer'),
        ('Developer', 'Team Lead'),
        ('Intern', 'Team Lead'),
        ('Manager', 'Team Lead'),
        ('Intern', 'Director')
    ]
    
    for a, b in test_pairs:
        # Find common upper bounds
        upper_bounds = []
        for node in nodes:
            if nx.has_path(G, a, node) and nx.has_path(G, b, node):
                upper_bounds.append(node)
        
        # Find the least upper bound (minimum element of upper bounds)
        lub = None
        for ub in upper_bounds:
            is_least = True
            for other_ub in upper_bounds:
                if ub != other_ub and nx.has_path(G, ub, other_ub):
                    is_least = False
                    break
            if is_least:
                lub = ub
                break
        
        print(f"   Join({a:>10}, {b:>10}) = {lub:>10} | Upper bounds: {upper_bounds}")
    
    # Check for greatest lower bound (meet) existence
    print("\n2. GREATEST LOWER BOUND (Meet) Analysis:")
    print("-" * 40)
    
    for a, b in test_pairs:
        # Find common lower bounds
        lower_bounds = []
        for node in nodes:
            if nx.has_path(G, node, a) and nx.has_path(G, node, b):
                lower_bounds.append(node)
        
        # Find the greatest lower bound (maximum element of lower bounds)
        glb = None
        for lb in lower_bounds:
            is_greatest = True
            for other_lb in lower_bounds:
                if lb != other_lb and nx.has_path(G, other_lb, lb):
                    is_greatest = False
                    break
            if is_greatest:
                glb = lb
                break
        
        print(f"   Meet({a:>10}, {b:>10}) = {glb:>10} | Lower bounds: {lower_bounds}")
    
    # Check lattice properties
    print("\n3. LATTICE PROPERTIES:")
    print("-" * 40)
    
    # Check if it's a total order (chain)
    is_chain = len(nodes) == (len(relations) + 1)
    print(f"   • Total Order (Chain): {is_chain}")
    
    # Check for unique minimal element
    minimal_elements = [node for node in nodes if G.in_degree(node) == 0]
    has_unique_minimal = len(minimal_elements) == 1
    print(f"   • Unique Minimal Element: {has_unique_minimal} ({minimal_elements[0] if minimal_elements else 'None'})")
    
    # Check for unique maximal element
    maximal_elements = [node for node in nodes if G.out_degree(node) == 0]
    has_unique_maximal = len(maximal_elements) == 1
    print(f"   • Unique Maximal Element: {has_unique_maximal} ({maximal_elements[0] if maximal_elements else 'None'})")
    
    # For a chain, it's automatically a lattice
    forms_lattice = is_chain
    print(f"   • Forms a Lattice: {forms_lattice}")
    
    if forms_lattice:
        print("\n4. ADDITIONAL LATTICE PROPERTIES:")
        print("-" * 40)
        print("   • Distributive: Yes (all chains are distributive lattices)")
        print("   • Bounded: Yes (has both minimum and maximum elements)")
        print("   • Complete: Yes (finite lattice)")
        print("   • Modular: Yes (all chains are modular)")
        print("   • Complemented: No (not all elements have complements)")
        
        print("\n5. LATTICE OPERATIONS:")
        print("-" * 40)
        print("   In this chain lattice:")
        print("   - Join(a,b) = max(a,b) (higher position in hierarchy)")
        print("   - Meet(a,b) = min(a,b) (lower position in hierarchy)")

def demonstrate_access_control():
    """
    Demonstrate how the hierarchy can be used for access control
    """
    print("\n" + "="*60)
    print("ACCESS CONTROL DEMONSTRATION")
    print("="*60)
    
    # Define permission levels
    hierarchy_levels = {
        'Intern': 1,
        'Developer': 2,
        'Team Lead': 3,
        'Manager': 4,
        'Director': 5
    }
    
    # Define some resources with required access levels
    resources = {
        'Code Repository': 'Developer',
        'Team Dashboard': 'Team Lead', 
        'Budget Reports': 'Manager',
        'Company Strategy': 'Director'
    }
    
    # Test access for different employees
    test_cases = [
        ('Intern', 'Code Repository'),
        ('Developer', 'Team Dashboard'),
        ('Team Lead', 'Budget Reports'),
        ('Manager', 'Company Strategy'),
        ('Director', 'Budget Reports')
    ]
    
    print("\nAccess Control Tests:")
    print("-" * 50)
    
    for employee, resource in test_cases:
        required_level = resources[resource]
        employee_level = hierarchy_levels[employee]
        required_level_num = hierarchy_levels[required_level]
        
        has_access = employee_level >= required_level_num
        
        access_symbol = "✅ GRANTED" if has_access else "❌ DENIED"
        print(f"   {employee:>10} accessing {resource:>20}: {access_symbol}")
        print(f"     Reason: {employee} ({employee_level}) {'≥' if has_access else '<'} {required_level} ({required_level_num})")
        print()

def main():
    """
    Main function to run the complete analysis
    """
    print("EMPLOYEE HIERARCHY ANALYSIS")
    print("=" * 50)
    print("Analyzing the hierarchy: Intern < Developer < Team Lead < Manager < Director")
    print()
    
    try:
        # Create and display the Hasse diagram
        G, employees, relations = create_hasse_diagram()
        
        # Analyze lattice properties
        analyze_lattice_properties(G, employees, relations)
        
        # Demonstrate access control application
        demonstrate_access_control()
        
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        print("The employee hierarchy forms a TOTALLY ORDERED DISTRIBUTIVE LATTICE.")
        print("This means:")
        print("1. Every pair of positions is comparable")
        print("2. Every pair has unique join (supremum) and meet (infimum)")
        print("3. The structure is ideal for access control systems")
        print("4. Join = higher position, Meet = lower position")
        
    except ImportError as e:
        print(f"Error: Required package not found. {e}")
        print("Please install required packages using:")
        print("pip install networkx matplotlib")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()