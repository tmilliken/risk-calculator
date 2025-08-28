import json
import os
from datetime import datetime

class FuturesCalculator:
    def __init__(self):
        self.position_size = 0
        self.entry_price = 0
        self.stop_loss = 0
        self.take_profit = 0
        self.account_balance = 0
        self.tick_size = 0.25
        self.tick_value = 1.25
        self.data_file = "futures_calculator_data.json"
    
    def save_data(self):
        """Save current parameters to file"""
        data = {
            "last_updated": datetime.now().isoformat(),
            "entry_price": self.entry_price,
            "stop_loss": self.stop_loss,
            "take_profit": self.take_profit,
            "position_size": self.position_size,
            "account_balance": self.account_balance,
            "tick_size": self.tick_size,
            "tick_value": self.tick_value
        }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"✅ Data saved to {self.data_file}")
        except Exception as e:
            print(f"❌ Error saving data: {e}")
    
    def load_data(self):
        """Load previously saved parameters"""
        if not os.path.exists(self.data_file):
            return None
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            # Load the data
            self.entry_price = data.get("entry_price", 0)
            self.stop_loss = data.get("stop_loss", 0)
            self.take_profit = data.get("take_profit", 0)
            self.position_size = data.get("position_size", 0)
            self.account_balance = data.get("account_balance", 0)
            self.tick_size = data.get("tick_size", 0.25)
            self.tick_value = data.get("tick_value", 1.25)
            
            return data
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return None
    
    def display_saved_data(self, data):
        """Display previously saved data"""
        if not data:
            return
        
        print("\n" + "=" * 40)
        print("PREVIOUSLY SAVED VALUES:")
        print("=" * 40)
        print(f"Last updated: {data.get('last_updated', 'Unknown')}")
        print(f"Entry Price: ${data.get('entry_price', 0):,.2f}")
        print(f"Stop Loss: ${data.get('stop_loss', 0):,.2f}")
        print(f"Take Profit: ${data.get('take_profit', 0):,.2f}")
        print(f"Position Size: {data.get('position_size', 0)} contracts")
        print(f"Account Balance: ${data.get('account_balance', 0):,.2f}")
        print(f"Tick Size: {data.get('tick_size', 0.25)}")
        print(f"Tick Value: ${data.get('tick_value', 1.25)}")
        print("=" * 40)
    
    def set_trade_parameters(self, entry_price, stop_loss, take_profit, position_size, 
                           account_balance, tick_size=0.25, tick_value=1.25):
        """Set all trade parameters"""
        self.entry_price = entry_price
        self.stop_loss = stop_loss
        self.take_profit = take_profit
        self.position_size = position_size
        self.account_balance = account_balance
        self.tick_size = tick_size
        self.tick_value = tick_value
    
    def calculate_risk_reward(self):
        """Calculate risk/reward ratio"""
        risk_per_contract = abs(self.entry_price - self.stop_loss)
        reward_per_contract = abs(self.take_profit - self.entry_price)
        
        if risk_per_contract == 0:
            return None
        
        return reward_per_contract / risk_per_contract
    
    def calculate_dollar_risk(self):
        """Calculate total dollar risk"""
        risk_per_contract = abs(self.entry_price - self.stop_loss)
        ticks_at_risk = risk_per_contract / self.tick_size
        return ticks_at_risk * self.tick_value * self.position_size
    
    def calculate_dollar_reward(self):
        """Calculate total dollar reward"""
        reward_per_contract = abs(self.take_profit - self.entry_price)
        ticks_of_reward = reward_per_contract / self.tick_size
        return ticks_of_reward * self.tick_value * self.position_size
    
    def calculate_risk_percentage(self):
        """Calculate risk as percentage of account"""
        dollar_risk = self.calculate_dollar_risk()
        if self.account_balance == 0:
            return 0
        return (dollar_risk / self.account_balance) * 100
    
    def calculate_position_size_for_risk(self, max_risk_percentage):
        """Calculate position size based on maximum risk percentage"""
        max_dollar_risk = (max_risk_percentage / 100) * self.account_balance
        risk_per_contract = abs(self.entry_price - self.stop_loss)
        ticks_at_risk = risk_per_contract / self.tick_size
        risk_per_contract_dollars = ticks_at_risk * self.tick_value
        
        if risk_per_contract_dollars == 0:
            return 0
        
        return int(max_dollar_risk / risk_per_contract_dollars)
    
    def print_analysis(self):
        """Print complete trade analysis"""
        print("=" * 50)
        print("FUTURES TRADE ANALYSIS")
        print("=" * 50)
        print(f"Entry Price: ${self.entry_price:,.2f}")
        print(f"Stop Loss: ${self.stop_loss:,.2f}")
        print(f"Take Profit: ${self.take_profit:,.2f}")
        print(f"Position Size: {self.position_size} contracts")
        print(f"Account Balance: ${self.account_balance:,.2f}")
        print(f"Tick Size: ${self.tick_size}")
        print(f"Tick Value: ${self.tick_value}")
        print("-" * 50)
        
        rr_ratio = self.calculate_risk_reward()
        if rr_ratio:
            print(f"Risk/Reward Ratio: 1:{rr_ratio:.2f}")
        
        dollar_risk = self.calculate_dollar_risk()
        dollar_reward = self.calculate_dollar_reward()
        risk_pct = self.calculate_risk_percentage()
        
        print(f"Dollar Risk: ${dollar_risk:,.2f}")
        print(f"Dollar Reward: ${dollar_reward:,.2f}")
        print(f"Risk Percentage: {risk_pct:.2f}%")
        
        print("-" * 50)
        print("POSITION SIZE RECOMMENDATIONS:")
        for risk_pct in [0.5, 1, 2, 3]:
            recommended_size = self.calculate_position_size_for_risk(risk_pct)
            print(f"For {risk_pct}% risk: {recommended_size} contracts")


def get_input_with_default(prompt, default_value, input_type=float):
    """Get user input with default value option"""
    full_prompt = f"{prompt} (default: {default_value}): "
    user_input = input(full_prompt).strip()
    
    if user_input == "":
        return input_type(default_value)
    else:
        return input_type(user_input)


def main():
    calc = FuturesCalculator()
    
    print("Futures Risk/Reward Calculator")
    print("=" * 40)
    
    # Try to load previously saved data
    saved_data = calc.load_data()
    if saved_data:
        calc.display_saved_data(saved_data)
        use_saved = input("\nUse saved values? (y/n, default: n): ").lower().strip()
        
        if use_saved == 'y' or use_saved == 'yes':
            # Data is already loaded into calc object
            calc.print_analysis()
            
            # Additional analysis
            print("\n" + "=" * 50)
            print("TRADE EVALUATION:")
            rr_ratio = calc.calculate_risk_reward()
            risk_pct = calc.calculate_risk_percentage()
            
            if rr_ratio and rr_ratio >= 2:
                print("✅ Good risk/reward ratio (2:1 or better)")
            elif rr_ratio and rr_ratio >= 1:
                print("⚠️  Acceptable risk/reward ratio")
            else:
                print("❌ Poor risk/reward ratio (consider adjusting)")
            
            if risk_pct <= 1:
                print("✅ Conservative risk level (1% or under)")
            elif risk_pct <= 3:
                print("⚠️  Moderate risk level (within 3% max)")
            else:
                print("❌ HIGH RISK - Exceeds 3% maximum risk threshold!")
            
            return
    
    try:
        # Get user input (with defaults if data was loaded)
        print("\nEnter new values (press Enter to use default/saved values):")
        
        if saved_data:
            entry_price = get_input_with_default("Enter entry price", calc.entry_price)
            stop_loss = get_input_with_default("Enter stop loss price", calc.stop_loss)
            take_profit = get_input_with_default("Enter take profit price", calc.take_profit)
            position_size = get_input_with_default("Enter position size (contracts)", calc.position_size, int)
            account_balance = get_input_with_default("Enter account balance", calc.account_balance)
        else:
            entry_price = float(input("Enter entry price: $"))
            stop_loss = float(input("Enter stop loss price: $"))
            take_profit = float(input("Enter take profit price: $"))
            position_size = int(input("Enter position size (contracts): "))
            account_balance = float(input("Enter account balance: $"))
        
        # Optional: Get tick size and value for specific futures
        print("\nOptional - Enter tick size and value (press Enter for defaults):")
        
        if saved_data:
            tick_size = get_input_with_default("Tick size", calc.tick_size)
            tick_value = get_input_with_default("Tick value", calc.tick_value)
        else:
            tick_size_input = input("Tick size (default 0.25): ")
            tick_size = float(tick_size_input) if tick_size_input else 0.25
            
            tick_value_input = input("Tick value (default $1.25): ")
            tick_value = float(tick_value_input) if tick_value_input else 1.25
        
        # Set parameters and calculate
        calc.set_trade_parameters(entry_price, stop_loss, take_profit, 
                                position_size, account_balance, tick_size, tick_value)
        
        # Save the data
        calc.save_data()
        
        # Display results
        calc.print_analysis()
        
        # Additional analysis
        print("\n" + "=" * 50)
        print("TRADE EVALUATION:")
        rr_ratio = calc.calculate_risk_reward()
        risk_pct = calc.calculate_risk_percentage()
        
        if rr_ratio and rr_ratio >= 2:
            print("✅ Good risk/reward ratio (2:1 or better)")
        elif rr_ratio and rr_ratio >= 1:
            print("⚠️  Acceptable risk/reward ratio")
        else:
            print("❌ Poor risk/reward ratio (consider adjusting)")
        
        if risk_pct <= 1:
            print("✅ Conservative risk level (1% or under)")
        elif risk_pct <= 3:
            print("⚠️  Moderate risk level (within 3% max)")
        else:
            print("❌ HIGH RISK - Exceeds 3% maximum risk threshold!")
            
    except ValueError:
        print("Error: Please enter valid numbers")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()