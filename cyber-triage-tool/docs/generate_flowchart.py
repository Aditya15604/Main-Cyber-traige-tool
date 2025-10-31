import os
import matplotlib.pyplot as plt
import networkx as nx

def create_flowchart():
    # Create a new directed graph
    G = nx.DiGraph()
    
    # Add nodes
    nodes = [
        ('user', 'User'),
        ('interface', 'Interface'),
        ('mode', 'Choose Mode'),
        ('web', 'Flask Web App\n(Web Interface)'),
        ('cli', 'Main CLI'),
        ('engine', 'Triage Engine'),
        ('collector', 'File Collector'),
        ('analyzers', 'Analyzers'),
        ('entropy', 'Entropy Analyzer'),
        ('pe', 'PE File Analyzer'),
        ('yara', 'YARA Analyzer'),
        ('report', 'Report Writer'),
        ('json', 'JSON Report'),
        ('html', 'HTML Report'),
        ('end', 'User')
    ]
    
    # Add nodes to graph
    for node_id, label in nodes:
        G.add_node(node_id, label=label)
    
    # Add edges
    edges = [
        ('user', 'interface', 'starts'),
        ('interface', 'mode', ''),
        ('mode', 'web', 'Web Interface'),
        ('mode', 'cli', 'CLI'),
        ('web', 'engine', 'API Calls'),
        ('cli', 'engine', 'Commands'),
        ('engine', 'collector', 'Collect System Data'),
        ('collector', 'analyzers', 'Files'),
        ('analyzers', 'entropy', ''),
        ('analyzers', 'pe', ''),
        ('analyzers', 'yara', ''),
        ('entropy', 'report', ''),
        ('pe', 'report', ''),
        ('yara', 'report', ''),
        ('report', 'json', ''),
        ('report', 'html', ''),
        ('json', 'end', ''),
        ('html', 'end', '')
    ]
    
    for src, dst, label in edges:
        G.add_edge(src, dst, label=label)
    
    # Set up the plot
    plt.figure(figsize=(16, 12))
    pos = {
        'user': (0, 2),
        'interface': (2, 2),
        'mode': (4, 2),
        'web': (6, 3),
        'cli': (6, 1),
        'engine': (8, 2),
        'collector': (10, 2),
        'analyzers': (12, 2),
        'entropy': (14, 3),
        'pe': (14, 2),
        'yara': (14, 1),
        'report': (16, 2),
        'json': (18, 3),
        'html': (18, 1),
        'end': (20, 2)
    }
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_size=3000, node_color='lightblue', edgecolors='black')
    
    # Draw edges
    nx.draw_networkx_edges(G, pos, width=1.5, arrowstyle='-|>', arrowsize=20)
    
    # Draw node labels
    node_labels = {node[0]: node[1] for node in nodes}
    nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=8)
    
    # Draw edge labels
    edge_labels = {(src, dst): data['label'] for src, dst, data in G.edges(data=True) if data['label']}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
    
    # Save the figure
    output_path = os.path.join('d:\\BE Major Project All\\my choice\\cyber-triage-tool\\docs', 'cyber_triage_flow.png')
    plt.title('Cyber Triage Tool - System Flow', fontsize=16, pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Flow chart saved as: {output_path}")

if __name__ == "__main__":
    create_flowchart()