import os

def create_project_structure():
    """
    Creates the complete folder structure for the MoonLight Energy Solutions project
    """
    
    print("🚀 Setting up MoonLight Energy Solutions project structure...\n")
    
    # Define the folder structure
    folders = [
        '.vscode',
        '.github/workflows',
        'notebooks',
        'tests',
        'scripts',
        'app',
        '.streamlit',
    ]
    
    # Create folders
    print("📁 Creating folders...")
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"   ✓ {folder}/")
    
    print("\n📄 Creating __init__.py files...")
    # Create __init__.py files for Python packages
    init_folders = ['notebooks', 'tests', 'scripts', 'app']
    for folder in init_folders:
        init_file = os.path.join(folder, '__init__.py')
        with open(init_file, 'w') as f:
            f.write(f'"""\n')
            f.write(f'{folder.capitalize()} Package\n')
            f.write(f'MoonLight Energy Solutions - Solar Farm Analysis\n')
            f.write(f'"""\n')
        print(f"   ✓ {init_file}")
    
    print("\n📝 Creating README files...")
    # Create README files with descriptions
    readme_contents = {
        'notebooks/README.md': '''# Notebooks

This folder contains Jupyter notebooks for exploratory data analysis (EDA).

## Files:
- `eda_analysis.ipynb` - Main exploratory data analysis notebook
- `statistical_analysis.ipynb` - Statistical tests and hypothesis testing
- `visualization.ipynb` - Advanced visualizations and plots

## Usage:
```bash
jupyter notebook notebooks/eda_analysis.ipynb
```
''',
        'scripts/README.md': '''# Scripts

Python scripts for data processing, analysis, and utility functions.

## Files:
- `data_loader.py` - Data loading and preprocessing functions
- `data_cleaner.py` - Data cleaning and validation
- `visualizations.py` - Reusable visualization functions
- `statistical_tests.py` - Statistical analysis functions

## Usage:
```python
from scripts.data_loader import load_solar_data
df = load_solar_data('path/to/data.csv')
```
''',
        'app/README.md': '''# Streamlit Dashboard Application

Interactive dashboard for visualizing solar farm data insights.

## Files:
- `main.py` - Main Streamlit application
- `utils.py` - Utility functions for data processing and visualization
- `components.py` - Reusable Streamlit components

## Running the Dashboard:
```bash
streamlit run app/main.py
```

## Deployment:
Deploy to Streamlit Community Cloud following the instructions in the main README.
''',
        'tests/README.md': '''# Tests

Unit tests for the project using pytest.

## Running Tests:
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=scripts --cov=app tests/

# Run specific test file
pytest tests/test_data_loader.py
```

## Test Structure:
- `test_data_loader.py` - Tests for data loading functions
- `test_data_cleaner.py` - Tests for data cleaning functions
- `test_visualizations.py` - Tests for visualization functions
'''
    }
    
    for filepath, content in readme_contents.items():
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"   ✓ {filepath}")
    
    print("\n⚙️  Creating configuration files...")
    
    # Create .vscode/settings.json
    vscode_settings = '''{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "python.testing.unittestEnabled": false,
    "python.testing.pytestEnabled": true,
    "python.testing.pytestArgs": [
        "tests"
    ],
    "files.exclude": {
        "**/__pycache__": true,
        "**/*.pyc": true,
        ".pytest_cache": true
    }
}'''
    
    with open('.vscode/settings.json', 'w') as f:
        f.write(vscode_settings)
    print("   ✓ .vscode/settings.json")
    
    # Create .github/workflows/unittests.yml
    workflow_content = '''name: Unit Tests

on:
  push:
    branches: [ main, task-*, dashboard-* ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run tests with coverage
      run: |
        pytest tests/ --cov=scripts --cov=app --cov-report=xml --cov-report=term
    
    - name: Upload coverage reports
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        flags: unittests
        name: codecov-umbrella
'''
    
    with open('.github/workflows/unittests.yml', 'w') as f:
        f.write(workflow_content)
    print("   ✓ .github/workflows/unittests.yml")
    
    # Create .streamlit/config.toml
    streamlit_config = '''[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
port = 8501
enableCORS = false
'''
    
    with open('.streamlit/config.toml', 'w') as f:
        f.write(streamlit_config)
    print("   ✓ .streamlit/config.toml")
    
    print("\n🧪 Creating test files...")
    # Create basic test file
    test_content = '''"""
Basic test file for MoonLight Energy Solutions project
"""
import pytest
import pandas as pd
import numpy as np

def test_example():
    """Example test - should always pass"""
    assert True

def test_pandas_import():
    """Test that pandas is properly installed"""
    df = pd.DataFrame({'A': [1, 2, 3]})
    assert len(df) == 3

def test_numpy_import():
    """Test that numpy is properly installed"""
    arr = np.array([1, 2, 3])
    assert len(arr) == 3

# Add more tests as you develop your scripts
'''
    
    with open('tests/test_basic.py', 'w') as f:
        f.write(test_content)
    print("   ✓ tests/test_basic.py")
    
    print("\n📦 Creating utility script templates...")
    
    # Create data_loader.py template
    data_loader_content = '''"""
Data loading utilities for solar farm data
"""
import pandas as pd
import numpy as np
from typing import Optional

def load_solar_data(filepath: str, parse_dates: bool = True) -> pd.DataFrame:
    """
    Load solar radiation data from CSV file
    
    Args:
        filepath: Path to the CSV file
        parse_dates: Whether to parse timestamp column as datetime
    
    Returns:
        DataFrame with solar data
    """
    df = pd.read_csv(filepath)
    
    if parse_dates and 'Timestamp' in df.columns:
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        df.set_index('Timestamp', inplace=True)
    
    return df

def get_data_info(df: pd.DataFrame) -> dict:
    """
    Get basic information about the dataset
    
    Args:
        df: Input DataFrame
    
    Returns:
        Dictionary with dataset information
    """
    info = {
        'shape': df.shape,
        'columns': df.columns.tolist(),
        'dtypes': df.dtypes.to_dict(),
        'missing_values': df.isnull().sum().to_dict(),
        'memory_usage': df.memory_usage(deep=True).sum()
    }
    return info
'''
    
    with open('scripts/data_loader.py', 'w') as f:
        f.write(data_loader_content)
    print("   ✓ scripts/data_loader.py")
    
    # Create app/main.py template
    app_main_content = '''"""
MoonLight Energy Solutions - Streamlit Dashboard
Main application file
"""
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="MoonLight Energy Solutions",
    page_icon="🌞",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🌞 MoonLight Energy Solutions")
st.subheader("Solar Farm Data Analysis Dashboard")

st.markdown("""
This dashboard provides interactive visualizations and insights from solar radiation 
measurement data across Benin, Sierra Leone, and Togo.
""")

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Overview", "Time Series Analysis", "Correlation Analysis", "Wind Analysis"]
)

# Placeholder content
if page == "Overview":
    st.header("📊 Dataset Overview")
    st.info("Upload your data and explore summary statistics here.")
    
elif page == "Time Series Analysis":
    st.header("📈 Time Series Analysis")
    st.info("Visualize solar radiation trends over time.")
    
elif page == "Correlation Analysis":
    st.header("🔗 Correlation Analysis")
    st.info("Explore relationships between variables.")
    
elif page == "Wind Analysis":
    st.header("💨 Wind Analysis")
    st.info("Analyze wind patterns and distributions.")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ by 10 Academy")
'''
    
    with open('app/main.py', 'w') as f:
        f.write(app_main_content)
    print("   ✓ app/main.py")
    
    # Create app/utils.py template
    app_utils_content = '''"""
Utility functions for the Streamlit dashboard
"""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def create_time_series_plot(df: pd.DataFrame, column: str, title: str):
    """
    Create a time series plot using Plotly
    
    Args:
        df: DataFrame with datetime index
        column: Column name to plot
        title: Plot title
    
    Returns:
        Plotly figure object
    """
    fig = px.line(df, y=column, title=title)
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title=column,
        hovermode='x unified'
    )
    return fig

def create_correlation_heatmap(df: pd.DataFrame, columns: list):
    """
    Create a correlation heatmap
    
    Args:
        df: Input DataFrame
        columns: List of columns to include
    
    Returns:
        Plotly figure object
    """
    corr_matrix = df[columns].corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdBu',
        zmid=0
    ))
    
    fig.update_layout(title="Correlation Heatmap")
    return fig
'''
    
    with open('app/utils.py', 'w') as f:
        f.write(app_utils_content)
    print("   ✓ app/utils.py")
    
    print("\n" + "="*60)
    print("✅ Project structure created successfully!")
    print("="*60)
    
    print("\n📋 Next Steps:")
    print("   1. Place your CSV files in a folder outside this repo (e.g., ../project-data/)")
    print("   2. Create a new branch: git checkout -b task-1")
    print("   3. Add and commit: git add . && git commit -m 'feat: initial project setup'")
    print("   4. Push to GitHub: git push origin task-1")
    print("   5. Start analysis in notebooks/eda_analysis.ipynb")
    print("\n🚀 Happy coding!\n")

if __name__ == "__main__":
    create_project_structure()