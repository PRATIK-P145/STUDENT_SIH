#!/usr/bin/env python3
import json
import argparse
from blockchain.fabric_simulator import FabricSimulator
from organizations.farmer_org import FarmerOrg
from organizations.collector_org import CollectorOrg
from organizations.tester_org import TesterOrg

class AyurvedicSupplyChainCLI:
    def __init__(self):
        self.fabric = FabricSimulator()
        self.organizations = {}
        self.setup_network()
    
    def setup_network(self):
        """Setup the initial network with three organizations"""
        # Register organizations
        farmer_org = self.fabric.register_organization("OrganicFarmers", "farmer")
        collector_org = self.fabric.register_organization("HerbCollectors", "collector")
        tester_org = self.fabric.register_organization("QualityTesters", "tester")
        
        # Create organization objects
        self.organizations['farmer'] = FarmerOrg(farmer_org['org_id'], self.fabric)
        self.organizations['collector'] = CollectorOrg(collector_org['org_id'], self.fabric)
        self.organizations['tester'] = TesterOrg(tester_org['org_id'], self.fabric)
        
        print("✓ Ayurvedic Supply Chain Network Initialized")
        print(f"✓ Registered organizations: Farmer, Collector, Tester")
    
    def display_blockchain_info(self):
        """Display blockchain information"""
        info = self.fabric.get_blockchain_info()
        print("\n=== Blockchain Information ===")
        print(f"Channel: {info['channel_name']}")
        print(f"Block Height: {info['block_height']}")
        print(f"Pending Transactions: {info['pending_transactions']}")
        print(f"Chain Valid: {info['is_valid']}")
        print(f"Organizations: {info['organizations']}")
    
    def run_demo_flow(self):
        """Run a complete demo flow"""
        print("\n=== Starting Demo Flow ===")
        
        # 1. Farmer registers a herb
        print("\n1. Farmer registering Ashwagandha herb...")
        result = self.organizations['farmer'].register_herb(
            "ASH001", "Ashwagandha", 100.0, "2024-01-15"
        )
        print(f"   Result: {result}")
        
        # 2. Farmer transfers to collector
        print("\n2. Farmer transferring herb to collector...")
        result = self.organizations['farmer'].transfer_to_collector(
            "ASH001", self.organizations['collector'].org_id
        )
        print(f"   Result: {result}")
        
        # 3. Collector transfers to tester
        print("\n3. Collector transferring herb to tester...")
        result = self.organizations['collector'].transfer_to_tester(
            "ASH001", self.organizations['tester'].org_id
        )
        print(f"   Result: {result}")
        
        # 4. Tester records test results
        print("\n4. Tester recording quality test results...")
        result = self.organizations['tester'].record_test_result(
            "ASH001", "purity_test", "pass", "High quality herb"
        )
        print(f"   Result: {result}")
        
        # 5. View herb history
        print("\n5. Viewing complete herb history...")
        history = self.organizations['farmer'].view_herb_history("ASH001")
        print(f"   History: {json.dumps(history, indent=2)}")
        
        self.display_blockchain_info()
    
    def interactive_mode(self):
        """Interactive command line interface"""
        while True:
            print("\n=== Ayurvedic Supply Chain CLI ===")
            print("1. Display Blockchain Info")
            print("2. Register New Herb (Farmer)")
            print("3. Transfer Herb to Collector")
            print("4. Transfer Herb to Tester")
            print("5. Record Test Results")
            print("6. View Herb History")
            print("7. Run Demo Flow")
            print("8. Exit")
            
            choice = input("\nEnter your choice (1-8): ").strip()
            
            if choice == '1':
                self.display_blockchain_info()
            
            elif choice == '2':
                herb_id = input("Herb ID: ")
                herb_name = input("Herb Name: ")
                quantity = float(input("Quantity: "))
                harvest_date = input("Harvest Date (YYYY-MM-DD): ")
                
                result = self.organizations['farmer'].register_herb(
                    herb_id, herb_name, quantity, harvest_date
                )
                print(f"Result: {result}")
            
            elif choice == '3':
                herb_id = input("Herb ID to transfer: ")
                result = self.organizations['farmer'].transfer_to_collector(
                    herb_id, self.organizations['collector'].org_id
                )
                print(f"Result: {result}")
            
            elif choice == '4':
                herb_id = input("Herb ID to transfer: ")
                result = self.organizations['collector'].transfer_to_tester(
                    herb_id, self.organizations['tester'].org_id
                )
                print(f"Result: {result}")
            
            elif choice == '5':
                herb_id = input("Herb ID: ")
                test_type = input("Test Type: ")
                result = input("Result (pass/fail): ")
                comments = input("Comments: ")
                
                result = self.organizations['tester'].record_test_result(
                    herb_id, test_type, result, comments
                )
                print(f"Result: {result}")
            
            elif choice == '6':
                herb_id = input("Herb ID: ")
                history = self.organizations['farmer'].view_herb_history(herb_id)
                print(f"History: {json.dumps(history, indent=2)}")
            
            elif choice == '7':
                self.run_demo_flow()
            
            elif choice == '8':
                print("Exiting...")
                break
            
            else:
                print("Invalid choice. Please try again.")

def main():
    parser = argparse.ArgumentParser(description='Ayurvedic Supply Chain Blockchain Simulator')
    parser.add_argument('--demo', action='store_true', help='Run demo flow')
    parser.add_argument('--interactive', action='store_true', help='Start interactive mode')
    
    args = parser.parse_args()
    
    cli = AyurvedicSupplyChainCLI()
    
    if args.demo:
        cli.run_demo_flow()
    elif args.interactive:
        cli.interactive_mode()
    else:
        # Default: run demo and then start interactive mode
        cli.run_demo_flow()
        cli.interactive_mode()

if __name__ == "__main__":
    main()