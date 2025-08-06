#!/usr/bin/env python3
"""
NumPy vs Pandas: Live Demonstration
Run this script to see exactly what each tool does with real examples
"""

import numpy as np
import pandas as pd
import time

def demonstrate_numpy():
    """Show what NumPy does with practical examples"""
    print("🧮 NUMPY DEMONSTRATION")
    print("=" * 50)
    
    # Example 1: Speed comparison
    print("1. SPEED COMPARISON: Calculate squares of 1 million numbers")
    
    # Python way (slow)
    numbers = list(range(1000000))
    start_time = time.time()
    squares_python = [x**2 for x in numbers]
    python_time = time.time() - start_time
    
    # NumPy way (fast)
    numbers_np = np.arange(1000000)
    start_time = time.time()
    squares_numpy = numbers_np ** 2
    numpy_time = time.time() - start_time
    
    print(f"Python list comprehension: {python_time:.4f} seconds")
    print(f"NumPy vectorized operation: {numpy_time:.4f} seconds")
    print(f"NumPy is {python_time/numpy_time:.1f}x faster!")
    
    # Example 2: Statistical analysis
    print("\n2. STATISTICAL ANALYSIS: Stock price analysis")
    
    # Simulate 30 days of stock prices
    np.random.seed(42)
    initial_price = 100
    daily_changes = np.random.normal(0.001, 0.02, 30)  # Mean 0.1%, volatility 2%
    prices = initial_price * np.cumprod(1 + daily_changes)
    
    print(f"Stock prices over 30 days:")
    print(f"Starting price: ${initial_price:.2f}")
    print(f"Ending price: ${prices[-1]:.2f}")
    print(f"Average price: ${np.mean(prices):.2f}")
    print(f"Highest price: ${np.max(prices):.2f}")
    print(f"Lowest price: ${np.min(prices):.2f}")
    print(f"Price volatility: {np.std(prices):.2f}")
    print(f"Total return: {((prices[-1] / initial_price) - 1) * 100:.2f}%")
    
    # Example 3: Mathematical operations
    print("\n3. MATHEMATICAL OPERATIONS: Portfolio analysis")
    
    # Portfolio of 5 stocks
    portfolio_weights = np.array([0.2, 0.3, 0.1, 0.25, 0.15])
    stock_returns = np.array([0.12, 0.08, 0.15, 0.10, 0.06])  # Annual returns
    
    portfolio_return = np.sum(portfolio_weights * stock_returns)
    print(f"Portfolio weights: {portfolio_weights}")
    print(f"Stock returns: {stock_returns}")
    print(f"Expected portfolio return: {portfolio_return:.3f} ({portfolio_return*100:.1f}%)")
    
    # Risk calculation
    covariance_matrix = np.random.rand(5, 5) * 0.01  # Simplified covariance
    portfolio_variance = np.dot(portfolio_weights, np.dot(covariance_matrix, portfolio_weights))
    portfolio_risk = np.sqrt(portfolio_variance)
    print(f"Portfolio risk (volatility): {portfolio_risk:.3f} ({portfolio_risk*100:.1f}%)")

def demonstrate_pandas():
    """Show what Pandas does with practical examples"""
    print("\n\n📊 PANDAS DEMONSTRATION")
    print("=" * 50)
    
    # Example 1: Create and explore data
    print("1. DATA CREATION AND EXPLORATION: Sales dataset")
    
    # Create sample sales data
    np.random.seed(42)
    sales_data = {
        'Date': pd.date_range('2023-01-01', periods=100, freq='D'),
        'Product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Headphones'], 100),
        'Salesperson': np.random.choice(['Alice', 'Bob', 'Charlie', 'Diana'], 100),
        'Quantity': np.random.randint(1, 10, 100),
        'Price': np.random.uniform(100, 2000, 100),
        'Customer_Age': np.random.randint(18, 65, 100),
        'Region': np.random.choice(['North', 'South', 'East', 'West'], 100)
    }
    
    df = pd.DataFrame(sales_data)
    df['Revenue'] = df['Quantity'] * df['Price']
    
    print("Dataset overview:")
    print(f"Shape: {df.shape} (rows, columns)")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nData types:")
    print(df.dtypes)
    
    # Example 2: Data analysis
    print("\n2. DATA ANALYSIS: Business insights")
    
    # Revenue by product
    product_revenue = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False)
    print("\nRevenue by Product:")
    print(product_revenue)
    
    # Top salespeople
    salesperson_performance = df.groupby('Salesperson').agg({
        'Revenue': 'sum',
        'Quantity': 'sum',
        'Date': 'count'  # Number of sales
    }).round(2)
    salesperson_performance.columns = ['Total_Revenue', 'Total_Quantity', 'Number_of_Sales']
    salesperson_performance['Avg_Sale_Value'] = (
        salesperson_performance['Total_Revenue'] / salesperson_performance['Number_of_Sales']
    ).round(2)
    
    print("\nSalesperson Performance:")
    print(salesperson_performance.sort_values('Total_Revenue', ascending=False))
    
    # Regional analysis
    regional_stats = df.groupby('Region').agg({
        'Revenue': ['sum', 'mean', 'count'],
        'Customer_Age': 'mean'
    }).round(2)
    
    print("\nRegional Analysis:")
    print(regional_stats)
    
    # Example 3: Data filtering and selection
    print("\n3. DATA FILTERING: Finding specific information")
    
    # High-value sales
    high_value_sales = df[df['Revenue'] > 5000]
    print(f"\nHigh-value sales (>$5000): {len(high_value_sales)} sales")
    print("Top 3 highest sales:")
    print(high_value_sales.nlargest(3, 'Revenue')[['Date', 'Product', 'Salesperson', 'Revenue']])
    
    # Sales trends by month
    df['Month'] = df['Date'].dt.month_name()
    monthly_sales = df.groupby('Month')['Revenue'].sum()
    print(f"\nMonthly sales trends:")
    print(monthly_sales.sort_values(ascending=False))
    
    # Customer demographics
    print(f"\nCustomer Demographics:")
    print(f"Average customer age: {df['Customer_Age'].mean():.1f} years")
    print(f"Age range: {df['Customer_Age'].min()} - {df['Customer_Age'].max()} years")
    
    age_groups = pd.cut(df['Customer_Age'], bins=[0, 25, 35, 50, 100], 
                       labels=['18-25', '26-35', '36-50', '50+'])
    age_revenue = df.groupby(age_groups)['Revenue'].sum()
    print("Revenue by age group:")
    print(age_revenue)

def compare_workflow():
    """Show how NumPy and Pandas work together"""
    print("\n\n🤝 NUMPY + PANDAS WORKING TOGETHER")
    print("=" * 50)
    
    # Create sample data with Pandas
    df = pd.DataFrame({
        'Product': ['A', 'B', 'C', 'D', 'E'],
        'Sales_Q1': [100, 150, 200, 120, 180],
        'Sales_Q2': [110, 140, 220, 130, 190],
        'Sales_Q3': [120, 160, 210, 140, 200],
        'Sales_Q4': [130, 170, 230, 150, 210]
    })
    
    print("Original sales data:")
    print(df)
    
    # Extract sales data as NumPy array for calculations
    sales_array = df[['Sales_Q1', 'Sales_Q2', 'Sales_Q3', 'Sales_Q4']].values
    print(f"\nSales array shape: {sales_array.shape}")
    
    # Use NumPy for mathematical operations
    total_sales = np.sum(sales_array, axis=1)
    avg_quarterly_sales = np.mean(sales_array, axis=1)
    growth_rates = np.diff(sales_array, axis=1) / sales_array[:, :-1] * 100
    
    # Add results back to DataFrame
    df['Total_Sales'] = total_sales
    df['Avg_Quarterly'] = avg_quarterly_sales.round(2)
    df['Q1_to_Q2_Growth'] = growth_rates[:, 0].round(2)
    df['Q2_to_Q3_Growth'] = growth_rates[:, 1].round(2)
    df['Q3_to_Q4_Growth'] = growth_rates[:, 2].round(2)
    
    print("\nEnhanced data with calculations:")
    print(df)
    
    # Use Pandas for business insights
    best_performer = df.loc[df['Total_Sales'].idxmax(), 'Product']
    most_consistent = df.loc[df[['Q1_to_Q2_Growth', 'Q2_to_Q3_Growth', 'Q3_to_Q4_Growth']].std(axis=1).idxmin(), 'Product']
    
    print(f"\nBusiness Insights:")
    print(f"Best performing product: {best_performer}")
    print(f"Most consistent growth: {most_consistent}")
    print(f"Average growth rate across all products: {growth_rates.mean():.2f}%")

def main():
    """Run all demonstrations"""
    print("🚀 NUMPY vs PANDAS: WHAT THEY ACTUALLY DO")
    print("=" * 60)
    print("This demo shows you exactly what NumPy and Pandas do with real examples")
    print("=" * 60)
    
    try:
        demonstrate_numpy()
        demonstrate_pandas()
        compare_workflow()
        
        print("\n" + "=" * 60)
        print("🎯 KEY TAKEAWAYS:")
        print("=" * 60)
        print("✅ NumPy: Fast math on large arrays of numbers")
        print("✅ Pandas: Data manipulation and analysis (like Excel++)")
        print("✅ Together: Complete data analysis workflow")
        print("\n🚀 You're ready to start learning both tools!")
        
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Run: python setup_environment.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()