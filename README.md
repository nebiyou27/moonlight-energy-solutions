
# 🌞 MoonLight Energy Solutions - Solar Farm Analysis

## 📋 Project Overview

This project performs comprehensive exploratory data analysis (EDA) on solar radiation measurement data from three African countries: **Benin**, **Sierra Leone**, and **Togo**. The analysis aims to identify high-potential regions for solar installation to support MoonLight Energy Solutions' long-term sustainability goals.

## 🎯 Business Objective

As an Analytics Engineer at MoonLight Energy Solutions, this analysis focuses on:
- Identifying key trends in solar radiation patterns
- Evaluating environmental factors affecting solar energy potential
- Providing data-driven recommendations for strategic solar investments
- Supporting operational efficiency through targeted insights

## 📊 Dataset

The dataset contains solar radiation measurements including:
- **Solar Irradiance**: GHI, DNI, DHI (W/m²)
- **Temperature**: Ambient and Module temperatures (°C)
- **Weather Conditions**: Wind speed, direction, humidity, pressure
- **Sensor Data**: Module A & B measurements, cleaning events
- **Time Series Data**: Timestamps for temporal analysis

## 🛠️ Technologies Used

- **Python 3.9+**: Core programming language
- **Pandas & NumPy**: Data manipulation and analysis
- **Matplotlib & Seaborn**: Data visualization
- **Plotly**: Interactive visualizations
- **SciPy**: Statistical analysis
- **Streamlit**: Interactive dashboard development
- **Jupyter Notebook**: Exploratory analysis
- **GitHub Actions**: CI/CD pipeline

## 📁 Project Structure

```
moonlight-energy-solutions/
├── .github/
│   └── workflows/          # CI/CD pipelines
├── .streamlit/            # Streamlit configuration
├── app/                   # Streamlit dashboard application
├── notebooks/             # Jupyter notebooks for EDA
├── scripts/               # Python scripts for data processing
├── tests/                 # Unit tests
├── data/                  # Data directory (gitignored)
├── requirements.txt       # Project dependencies
└── README.md             # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/moonlight-energy-solutions.git
   cd moonlight-energy-solutions
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the dataset**
   - Place CSV files in a `data/` folder outside the repository
   - Update paths in notebooks accordingly

### Running the Analysis

1. **Jupyter Notebooks**
   ```bash
   jupyter notebook
   # Navigate to notebooks/eda_analysis.ipynb
   ```

2. **Streamlit Dashboard** (Coming Soon)
   ```bash
   streamlit run app/main.py
   ```

## 📈 Key Analysis Components

### 1. Summary Statistics
- Central tendency measures (mean, median, mode)
- Dispersion metrics (std, variance, range)
- Distribution analysis

### 2. Data Quality Assessment
- Missing value analysis
- Outlier detection using Z-scores
- Data validation checks

### 3. Time Series Analysis
- Solar irradiance patterns over time
- Seasonal trends and variations
- Peak generation periods

### 4. Correlation Analysis
- Relationship between solar metrics
- Impact of weather conditions
- Temperature vs. irradiance patterns

### 5. Wind Analysis
- Wind rose visualizations
- Wind speed distribution
- Directional patterns

### 6. Environmental Impact
- Humidity effects on solar generation
- Temperature influences
- Cleaning event analysis

## 📊 Visualizations

The project includes:
- **Time series plots**: Trend analysis over time
- **Correlation heatmaps**: Variable relationships
- **Wind roses**: Wind pattern visualization
- **Histograms**: Distribution analysis
- **Scatter plots**: Bivariate relationships
- **Box plots**: Outlier identification

## 🧪 Testing

Run unit tests:
```bash
pytest tests/
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Development Workflow

- **Branch Naming**: `task-1`, `dashboard-dev`, `feature/xyz`
- **Commit Messages**: Follow conventional commits format
  - `feat:` New features
  - `fix:` Bug fixes
  - `docs:` Documentation updates
  - `style:` Code formatting
  - `refactor:` Code restructuring

