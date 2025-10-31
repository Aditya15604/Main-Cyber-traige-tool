# Cyber Triage Tool - System Flow Connections

## Connection List

| From | To | Data Flow |
|------|----|-----------|
| User | Web UI | Login/Interact, Commands |
| User | CLI | Commands, API Key |
| Web UI | Authentication | Auth Request |
| CLI | Authentication | API Key |
| Authentication | API Server | Auth Token |
| API Server | File System | File Operations |
| File System | Entropy Analysis | File Data |
| File System | PE Analyzer | PE Files |
| File System | YARA Scanner | Files to Scan |
| Entropy Analysis | API Server | Results |
| PE Analyzer | API Server | Results |
| YARA Scanner | API Server | Results |
| API Server | Report Generator | Analysis Data |
| Report Generator | API Server | Generated Reports |
| API Server | Database | Store Results |
| Database | API Server | Retrieve Data |
| API Server | Web UI | Responses, Reports |
| API Server | CLI | Command Output, Results |

## Description of Components

### User Interface Layer
- **User**: The end user interacting with the system
- **Web UI**: Web-based interface for the application
- **CLI**: Command Line Interface for advanced users

### Processing Layer
- **Authentication**: Handles user authentication and authorization
- **API Server**: Central processing unit for all requests

### Analysis Components
- **Entropy Analysis**: Analyzes file entropy for encryption/packing detection
- **PE Analyzer**: Analyzes Portable Executable files
- **YARA Scanner**: Scans files using YARA rules

### Data Layer
- **File System**: Stores and retrieves files for analysis
- **Database**: Stores analysis results and system data

### Reporting
- **Report Generator**: Creates reports from analysis results
