# Data Flow Diagrams (DFD) for Cyber Triage Tool

## DFD Level 0 (Context Diagram)

```mermaid
flowchart TD
    A[Security Analyst] -->|Uploads Files/Path| B[Cyber Triage Tool]
    B -->|Generates| C[Analysis Report]
    B -->|Stores| D[Case Data]
    E[Threat Intelligence] -->|Provides Data| B
    B -->|Queries| E
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#9f9,stroke:#333,stroke-width:2px
    style D fill:#f96,stroke:#333,stroke-width:2px
    style E fill:#9cf,stroke:#333,stroke-width:2px
```

## DFD Level 1 (Main Processes)

```mermaid
flowchart TD
    A[User] -->|1. Request Analysis| B[Web/CLI Interface]
    B -->|2. Scan Request| C[Triage Engine]
    C -->|3. Collect Files| D[File Collector]
    D -->|4. File List| C
    C -->|5. Analyze Files| E[Analysis Modules]
    E -->|6. Analysis Results| C
    C -->|7. Generate Report| F[Report Generator]
    F -->|8. Report Data| G[Reports Database]
    B -->|9. View Reports| G
    H[Threat Intelligence] -->|10. IOCs| E
    E -->|11. Query| H
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#9f9,stroke:#333,stroke-width:2px
    style D fill:#f96,stroke:#333,stroke-width:2px
    style E fill:#9cf,stroke:#333,stroke-width:2px
    style F fill:#f9f,stroke:#333,stroke-width:2px
    style G fill:#9f9,stroke:#333,stroke-width:2px
    style H fill:#ff9,stroke:#333,stroke-width:2px
```

## DFD Level 2 (Detailed Analysis Process)

```mermaid
flowchart TD
    A[File Collector] -->|1. File List| B[Triage Engine]
    
    subgraph Analysis [Analysis Process]
        B -->|2. File| C[Hash Generator]
        C -->|3. Hashes| D[Result Aggregator]
        
        B -->|4. File| E[Entropy Analyzer]
        E -->|5. Entropy Score| D
        
        B -->|6. File| F[PE File Analyzer]
        F -->|7. PE Metadata| D
        
        B -->|8. File| G[YARA Scanner]
        G -->|9. YARA Matches| D
        
        H[Threat Intel] -->|10. IOCs| G
        G -->|11. Query| H
    end
    
    D -->|12. Analysis Results| I[Report Generator]
    I -->|13. Store Report| J[Reports DB]
    I -->|14. Display Report| K[User Interface]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#9cf,stroke:#333,stroke-width:2px
    style D fill:#9f9,stroke:#333,stroke-width:2px
    style E fill:#9cf,stroke:#333,stroke-width:2px
    style F fill:#9cf,stroke:#333,stroke-width:2px
    style G fill:#9cf,stroke:#333,stroke-width:2px
    style H fill:#ff9,stroke:#333,stroke-width:2px
    style I fill:#f96,stroke:#333,stroke-width:2px
    style J fill:#9f9,stroke:#333,stroke-width:2px
    style K fill:#bbf,stroke:#333,stroke-width:2px
```

## DFD Components Description

### Level 0 (Context Diagram)
- **Security Analyst**: The primary user who interacts with the system
- **Cyber Triage Tool**: The main system that processes the analysis
- **Analysis Report**: The output containing analysis results
- **Case Data**: Storage for all case-related information
- **Threat Intelligence**: External threat data sources

### Level 1 (Main Processes)
- **Web/CLI Interface**: User interaction layer
- **Triage Engine**: Orchestrates the analysis workflow
- **File Collector**: Recursively gathers files for analysis
- **Analysis Modules**: Various analysis components (entropy, PE, YARA)
- **Report Generator**: Creates and formats analysis reports
- **Reports Database**: Stores generated reports
- **Threat Intelligence**: External threat data integration

### Level 2 (Detailed Analysis)
- **Hash Generator**: Creates file hashes for identification
- **Entropy Analyzer**: Calculates file entropy for encryption/packing detection
- **PE File Analyzer**: Examines Windows executable files
- **YARA Scanner**: Matches files against malware signatures
- **Result Aggregator**: Combines analysis results
- **Report Generator**: Formats and stores final reports

## How to View
These diagrams use Mermaid.js syntax and can be viewed in any Markdown viewer that supports Mermaid, such as:
- GitHub/GitLab Markdown viewers
- VS Code with Mermaid extension
- Mermaid Live Editor (https://mermaid.live/)
