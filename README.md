# S&P 500 Stock Analysis with LLM

An AI-powered stock analysis tool that uses local LLMs via Ollama to answer questions about S&P 500 stock performance over 1-5 year periods.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

- 📊 Real-time S&P 500 stock data fetching
- 🤖 Local LLM integration via Ollama
- 📈 Comprehensive performance metrics
- 💬 Natural language Q&A interface
- 🖥️ Clean web UI with Gradio

## Demo

Ask questions like:
- "How did this stock perform over the past year?"
- "Was this stock more volatile than average?"
- "What was the highest price point?"
- "Did the stock show positive returns?"

## Installation

### Prerequisites

- Python 3.8 or higher
- [Ollama](https://ollama.ai/) installed and running

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/sp500-stock-analysis.git
cd sp500-stock-analysis
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install and start Ollama:
```bash
# Install Ollama from https://ollama.ai/

# Pull a model (choose one):
ollama pull llama3.2
ollama pull llama3.1
ollama pull mistral
```

5. Start Ollama server:
```bash
ollama serve
```

## Usage

Run the application:
```bash
python app.py
```

The app will launch in your browser at `http://localhost:7860`

### Using the Interface

1. **Enter Stock Ticker**: Input any S&P 500 ticker (e.g., AAPL, MSFT, GOOGL)
2. **Select Time Period**: Choose 1-5 years of historical data
3. **Choose Model**: Select your preferred Ollama model
4. **Ask Question**: Enter your question about stock performance
5. **Analyze**: Click the button to get AI-powered insights

## Project Structure

```
sp500-stock-analysis/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── LICENSE               # MIT License
├── .gitignore           # Git ignore file
└── screenshots/         # Demo screenshots (optional)
```

## Calculated Metrics

The app analyzes and provides:

- **Total Return**: Percentage gain/loss over the period
- **Price Range**: Highest and lowest prices
- **Volatility**: Annualized standard deviation of returns
- **Trading Volume**: Average daily trading volume
- **Company Info**: Name, sector, and basic details

## Supported Ollama Models

- `llama3.2` (recommended)
- `llama3.1`
- `llama2`
- `mistral`
- `phi3`

Install models with: `ollama pull <model-name>`

## Requirements

See `requirements.txt`:
```
gradio>=4.0.0
yfinance>=0.2.0
pandas>=2.0.0
ollama>=0.1.0
```

## Troubleshooting

### "Error querying LLM"
- Ensure Ollama is running: `ollama serve`
- Check if the model is installed: `ollama list`
- Install the model: `ollama pull llama3.2`

### "No data found for ticker"
- Verify the ticker symbol is correct
- Ensure the ticker is from the S&P 500
- Check your internet connection

### Module not found errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Activate your virtual environment if using one

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- [Ollama](https://ollama.ai/) for local LLM inference
- [yfinance](https://github.com/ranaroussi/yfinance) for stock data
- [Gradio](https://gradio.app/) for the web interface

## Disclaimer

This tool is for educational and informational purposes only. It does not provide financial advice. Always consult with a qualified financial advisor before making investment decisions.