#!/usr/bin/env python3
"""
Test script to verify all packages are properly installed
"""

def test_imports():
    """Test if all required packages can be imported"""
    packages_to_test = [
        ("numpy", "np"),
        ("pandas", "pd"),
        ("matplotlib.pyplot", "plt"),
        ("seaborn", "sns"),
        ("scipy", None),
        ("sklearn", None),
        ("plotly.graph_objects", "go"),
        ("requests", None),
        ("jupyter", None)
    ]
    
    print("Testing package imports...")
    print("=" * 40)
    
    failed_imports = []
    
    for package_info in packages_to_test:
        package_name = package_info[0]
        alias = package_info[1]
        
        try:
            if alias:
                exec(f"import {package_name} as {alias}")
            else:
                exec(f"import {package_name}")
            print(f"✅ {package_name}")
        except ImportError as e:
            print(f"❌ {package_name}: {e}")
            failed_imports.append(package_name)
    
    print("\n" + "=" * 40)
    
    if failed_imports:
        print(f"❌ Failed imports: {', '.join(failed_imports)}")
        print("Run 'python setup_environment.py' to install missing packages")
        return False
    else:
        print("🎉 All packages imported successfully!")
        return True

def test_basic_functionality():
    """Test basic functionality of key packages"""
    print("\nTesting basic functionality...")
    print("=" * 40)
    
    try:
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
        
        # Test NumPy
        arr = np.array([1, 2, 3, 4, 5])
        print(f"✅ NumPy array creation: {arr}")
        
        # Test Pandas
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        print(f"✅ Pandas DataFrame creation:\n{df}")
        
        # Test Matplotlib (just create figure, don't display)
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3], [1, 4, 2])
        plt.close(fig)  # Close to avoid display
        print("✅ Matplotlib plot creation")
        
        print("\n🎉 All functionality tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Functionality test failed: {e}")
        return False

def main():
    print("🧪 Testing Python Data Analysis Environment")
    print("=" * 50)
    
    imports_ok = test_imports()
    if imports_ok:
        functionality_ok = test_basic_functionality()
        
        if functionality_ok:
            print("\n🚀 Your environment is ready for data analysis!")
            print("You can now start with the 30-day learning plan.")
        else:
            print("\n⚠️  Some functionality tests failed.")
    else:
        print("\n⚠️  Some packages are missing.")

if __name__ == "__main__":
    main()