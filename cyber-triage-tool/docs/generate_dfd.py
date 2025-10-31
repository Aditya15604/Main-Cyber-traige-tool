import os
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Rectangle, Circle

def create_clean_dfd():
    # Create a new directed graph
    G = nx.DiGraph()
    
    # Define components with their types and positions
    components = [
        # External Entities (left side)
        ('user', 'User', 'external', (1, 10)),
        
        # Main Interface Layer
        ('web_ui', 'Web UI', 'process', (5, 12)),
        ('cli', 'CLI', 'process', (5, 8)),
        
        # Authentication Layer
        ('auth', 'Authentication', 'process', (10, 10)),
        
        # Core Processing
        ('api', 'API Server', 'process', (15, 10)),
        
        # Analysis Layer
        ('entropy', 'Entropy Analysis', 'process', (20, 14)),
        ('pe_analyzer', 'PE Analyzer', 'process', (20, 10)),
        ('yara_scanner', 'YARA Scanner', 'process', (20, 6)),
        
        # Data Layer
        ('db', 'Database', 'datastore', (25, 14)),
        ('file_system', 'File System', 'datastore', (25, 6)),
        
        # Reporting
        ('report_gen', 'Report Generator', 'process', (15, 4))
    ]
    
    # Add components to graph
    for comp_id, label, shape, pos in components:
        G.add_node(comp_id, label=label, shape=shape, pos=pos)
    
    # Define data flows (simplified)
    flows = [
        # User to Interfaces
        ('user', 'web_ui', 'Login/Interact'),
        ('user', 'cli', 'Commands'),
        
        # Authentication Flows
        ('web_ui', 'auth', 'Auth Request'),
        ('cli', 'auth', 'API Key'),
        ('auth', 'api', 'Auth Token'),
        
        # API to Analysis
        ('api', 'file_system', 'File Operations'),
        ('file_system', 'entropy', 'File Data'),
        ('file_system', 'pe_analyzer', 'PE Files'),
        ('file_system', 'yara_scanner', 'Files to Scan'),
        
        # Analysis to API
        ('entropy', 'api', 'Results'),
        ('pe_analyzer', 'api', 'Results'),
        ('yara_scanner', 'api', 'Results'),
        
        # Reporting
        ('api', 'report_gen', 'Analysis Data'),
        ('report_gen', 'api', 'Generated Reports'),
        
        # Data Storage
        ('api', 'db', 'Store Results'),
        ('db', 'api', 'Retrieve Data'),
        
        # Response Paths
        ('api', 'web_ui', 'Responses'),
        ('api', 'cli', 'Command Output')
    ]
    
    # Create figure with larger size
    plt.figure(figsize=(28, 20))
    
    # Draw nodes with different shapes
    for node, data in G.nodes(data=True):
        x, y = data['pos']
        label = data['label']
        
        if data['shape'] == 'process':
            # Rectangle for processes
            plt.gca().add_patch(Rectangle(
                (x-2, y-0.8), 4, 1.6, 
                fill=True, facecolor='#e1f5fe', 
                edgecolor='#0288d1', linewidth=1.5, zorder=2
            ))
            plt.text(x, y, label, ha='center', va='center', 
                    fontsize=10, wrap=True, fontweight='bold')
            
        elif data['shape'] == 'datastore':
            # Cylinder for data stores
            ellipse = plt.Circle((x, y+0.5), 2.5, facecolor='#e8f5e9', 
                               edgecolor='#2e7d32', linewidth=1.5, zorder=2)
            rect = Rectangle((x-2.5, y-1), 5, 1.5, 
                           facecolor='#e8f5e9', edgecolor='#2e7d32', 
                           linewidth=1.5, zorder=1)
            plt.gca().add_patch(rect)
            plt.gca().add_patch(ellipse)
            plt.text(x, y-0.5, label, ha='center', va='center', 
                    fontsize=10, wrap=True, fontweight='bold')
            
        else:  # External entity (circle)
            plt.gca().add_patch(Circle(
                (x, y), 1.5, 
                fill=True, facecolor='#fff3e0', 
                edgecolor='#f57c00', linewidth=1.5, zorder=2
            ))
            plt.text(x, y, label, ha='center', va='center', 
                    fontsize=10, wrap=True, fontweight='bold')
    
    # Draw edges with labels
    for src, dst, label in flows:
        src_pos = G.nodes[src]['pos']
        dst_pos = G.nodes[dst]['pos']
        
        # Draw arrow
        arrow = plt.arrow(
            src_pos[0], src_pos[1],
            dst_pos[0]-src_pos[0], dst_pos[1]-src_pos[1],
            head_width=0.4, head_length=0.6,
            fc='#424242', ec='#424242',
            length_includes_head=True,
            zorder=1,
            width=0.005,
            shape='full',
            overhang=0.2
        )
        
        # Add label
        mid_x = (src_pos[0] + dst_pos[0]) / 2
        mid_y = (src_pos[1] + dst_pos[1]) / 2
        
        # Offset the label position for better visibility
        offset_x = (dst_pos[1] - src_pos[1]) * 0.15
        offset_y = -(dst_pos[0] - src_pos[0]) * 0.15
        
        plt.text(mid_x + offset_x, mid_y + offset_y, label,
                fontsize=9, ha='center', va='center',
                bbox=dict(facecolor='white', alpha=0.9, 
                         edgecolor='#e0e0e0', boxstyle='round,pad=0.3',
                         linewidth=1.5))
    
    # Add title and adjust layout
    plt.title('Cyber Triage Tool - Data Flow Diagram', 
             fontsize=22, pad=30, fontweight='bold')
    plt.axis('off')
    
    # Add legend
    legend_elements = [
        plt.Rectangle((0,0), 1, 1, facecolor='#e1f5fe', edgecolor='#0288d1', 
                     label='Process', linewidth=1.5),
        plt.Circle((0,0), 1, facecolor='#fff3e0', edgecolor='#f57c00', 
                  label='External Entity', linewidth=1.5),
        plt.Rectangle((0,0), 1, 0.6, facecolor='#e8f5e9', edgecolor='#2e7d32', 
                     label='Data Store', linewidth=1.5)
    ]
    
    # Add grid lines for better alignment
    for x in range(0, 30, 5):
        plt.axvline(x=x, color='#f0f0f0', linestyle='-', linewidth=0.5, zorder=0)
    for y in range(0, 20, 2):
        plt.axhline(y=y, color='#f0f0f0', linestyle='-', linewidth=0.5, zorder=0)
    
    plt.legend(handles=legend_elements, loc='lower center', 
              bbox_to_anchor=(0.5, -0.05), ncol=3, fontsize=12)
    
    # Set plot limits with more space
    plt.xlim(-2, 32)
    plt.ylim(-2, 22)
    plt.tight_layout()
    
    # Save the figure
    output_path = os.path.join('d:\\BE Major Project All\\my choice\\cyber-triage-tool\\docs', 
                              'cyber_triage_dfd_clean.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"Clean Data Flow Diagram saved as: {output_path}")

if __name__ == "__main__":
    create_clean_dfd()