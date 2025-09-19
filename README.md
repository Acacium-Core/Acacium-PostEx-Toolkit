# Acacium Automated Post-Exploitation & Lateral Movement Toolkit

This project provides a Python-based toolkit designed to automate common post-exploitation tasks and facilitate lateral movement within compromised networks. It's intended to integrate seamlessly with C2 frameworks like the Acacium C2 Framework, streamlining red team operations after initial access.

## Features

-   **Privilege Escalation:** Modules to identify and exploit privilege escalation vulnerabilities.
-   **Credential Dumping:** Tools for extracting credentials from various sources on a compromised host.
-   **Network Enumeration:** Scripts to map internal network segments, discover hosts, and identify services.
-   **Persistence Mechanisms:** Methods to establish and maintain access to compromised systems.
-   **Lateral Movement:** Techniques to move between systems within a network.
-   **Modular Design:** Easily extensible architecture to add new post-exploitation modules.

## Getting Started

### Prerequisites

-   Python 3.x
-   Integration with a C2 framework (e.g., Acacium C2 Framework) for command execution and data exfiltration.

### Setup

1.  **Clone the repository (if standalone) or navigate to the project directory:**

    ```bash
    # If standalone repo
    git clone <repository_url>
    cd Acacium-PostEx-Toolkit

    # If part of a larger project
    cd Acacium-PostEx-Toolkit
    ```

2.  **Install Python dependencies:**

    ```bash
    pip install -r requirements.txt # (requirements.txt will be created later)
    ```

3.  **Integrate with C2 Agent:**

    The `src/postex_orchestrator.py` script and its modules are designed to be executed via a C2 agent on a compromised host. Ensure your C2 agent can execute Python scripts.

## Usage

The `postex_orchestrator.py` script acts as a central point to load and execute various post-exploitation modules. It can be invoked by a C2 agent to perform specific tasks and report results back to the C2 server.

## License

This project is licensed under the [MIT License](LICENSE).

## Disclaimer

Please review the [Disclaimer](DISCLAIMER.md) for important information regarding the use of this software.
