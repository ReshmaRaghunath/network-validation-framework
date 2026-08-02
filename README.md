# Network Configuration Validation Framework

A Python-based tool to validate network device configurations against golden templates.

##  What This Project Does

This tool checks if network devices follow configuration standards:
- Validates hostname naming convention
- Verifies required NTP servers are configured
- Generates PASS/FAIL reports

##  Project Structure

network-validation/
├── python/
│ ├── validator.py # Main validation engine
│ └── golden_template.json # Configuration standards
├── sample_data/
│ └── sample_config.txt # Sample device config
└── README.md


##  How to Run

```bash
cd python
python3 validator.py

## Example Output

==================================================
  NETWORK CONFIGURATION VALIDATOR
==================================================

📄 Testing configuration: sample_data/sample_config.txt
--------------------------------------------------
✅ PASS - HOSTNAME: Hostname matches pattern
✅ PASS - NTP: All required NTP servers configured
--------------------------------------------------
🎉 Overall Status: PASSED

📋 Configuration Summary:
   Hostname: RTR-BLR-01
   NTP Servers: 10.0.0.1, 10.0.0.2

## Validation Rules

Check	Rule
Hostname	Must be RTR-[A-Z]{3}-[0-9]{2}
NTP Servers	Must have 10.0.0.1 and 10.0.0.2

## Technologies Used

Python 3.8+

JSON for templates

Regex for pattern matching

## Connect With Me

LinkedIn: https://www.linkedin.com/in/reshma-shetty-aa4a561a4/