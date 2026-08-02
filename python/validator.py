#!/usr/bin/env python3
"""
Network Configuration Validator
Compares device configurations against golden templates
"""

import json
import re
import os


class ConfigValidator:
    def __init__(self, template_path):
        """Initialize with a golden template"""
        with open(template_path, 'r') as f:
            self.template = json.load(f)
    
    def parse_config(self, config_text):
        """Extract key information from config text"""
        parsed = {
            "hostname": self._extract_hostname(config_text),
            "ntp_servers": self._extract_ntp_servers(config_text)
        }
        return parsed
    
    def _extract_hostname(self, config):
        """Extract hostname from configuration"""
        match = re.search(r'hostname\s+(\S+)', config)
        return match.group(1) if match else None
    
    def _extract_ntp_servers(self, config):
        """Extract NTP server IPs from configuration"""
        return re.findall(r'ntp server (\S+)', config)
    
    def validate_hostname(self, hostname):
        """Validate hostname against pattern"""
        if not hostname:
            return False, "Hostname not found"
        
        pattern = self.template.get("hostname_pattern")
        if not pattern:
            return True, "No hostname pattern defined"
        
        if re.match(pattern, hostname):
            return True, "Hostname matches pattern"
        else:
            return False, f"Hostname {hostname} doesn't match pattern {pattern}"
    
    def validate_ntp(self, ntp_servers):
        """Validate NTP configuration"""
        required = self.template.get("required_ntp_servers", [])
        if not required:
            return True, "No NTP requirements defined"
        
        missing = [s for s in required if s not in ntp_servers]
        if missing:
            return False, f"Missing NTP servers: {missing}"
        
        return True, "All required NTP servers configured"
    
    def validate_all(self, config_text):
        """Run all validations and return comprehensive results"""
        parsed = self.parse_config(config_text)
        
        results = {
            "hostname": self.validate_hostname(parsed["hostname"]),
            "ntp": self.validate_ntp(parsed["ntp_servers"]),
            "overall": None
        }
        
        all_passed = all(result[0] for result in results.values() if result is not None)
        results["overall"] = ("PASS" if all_passed else "FAIL", 
                             "All checks passed" if all_passed else "One or more checks failed")
        
        results["parsed_config"] = parsed
        
        return results


def main():
    """Main function to run validation"""
    print("=" * 50)
    print("  NETWORK CONFIGURATION VALIDATOR")
    print("=" * 50)
    print()
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Paths - FIXED: Using absolute path to avoid issues
    template_path = os.path.join(script_dir, "golden_template.json")
    config_path = os.path.abspath(os.path.join(script_dir, "../sample_data/sample_config.txt"))
    
    # Check if files exist
    if not os.path.exists(template_path):
        print(f"❌ ERROR: Template not found at: {template_path}")
        return
    
    if not os.path.exists(config_path):
        print(f"❌ ERROR: Config not found at: {config_path}")
        print("   Make sure sample_data folder is in the same directory as python/")
        return
    
    # Load config
    with open(config_path, 'r') as f:
        config_text = f.read()
    
    print(f"📄 Testing configuration: {config_path}")
    print("-" * 50)
    
    # Validate
    validator = ConfigValidator(template_path)
    results = validator.validate_all(config_text)
    
    # Print results
    for check, (passed, message) in results.items():
        if check == "parsed_config" or check == "overall":
            continue
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {check.upper()}: {message}")
    
    # Overall status
    print("-" * 50)
    if results["overall"][0] == "PASS":
        print("🎉 Overall Status: PASSED")
    else:
        print("❌ Overall Status: FAILED")
    
    # Show parsed config summary
    print("\n📋 Configuration Summary:")
    parsed = results["parsed_config"]
    print(f"   Hostname: {parsed['hostname']}")
    print(f"   NTP Servers: {', '.join(parsed['ntp_servers'])}")


if __name__ == "__main__":
    main()
