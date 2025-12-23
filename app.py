import gradio as gr
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import ollama
import json

def get_stock_data(ticker, years=1):
    """Fetch stock data for the specified ticker and time period."""
    try:
        stock = yf.Ticker(ticker)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365 * years)
        
        hist = stock.history(start=start_date, end=end_date)
        
        if hist.empty:
            return None, f"No data found for ticker {ticker}"
        
        # Calculate key metrics
        start_price = hist['Close'].iloc[0]
        end_price = hist['Close'].iloc[-1]
        total_return = ((end_price - start_price) / start_price) * 100
        
        high_price = hist['High'].max()
        low_price = hist['Low'].min()
        avg_volume = hist['Volume'].mean()
        
        # Calculate volatility (standard deviation of daily returns)
        daily_returns = hist['Close'].pct_change()
        volatility = daily_returns.std() * (252 ** 0.5) * 100  # Annualized
        
        # Get company info
        info = stock.info
        company_name = info.get('longName', ticker)
        sector = info.get('sector', 'Unknown')
        
        data_summary = {
            'ticker': ticker,
            'company_name': company_name,
            'sector': sector,
            'period_years': years,
            'start_date': start_date.strftime('%Y-%m-%d'),
            'end_date': end_date.strftime('%Y-%m-%d'),
            'start_price': round(start_price, 2),
            'end_price': round(end_price, 2),
            'total_return_pct': round(total_return, 2),
            'high_price': round(high_price, 2),
            'low_price': round(low_price, 2),
            'avg_daily_volume': int(avg_volume),
            'volatility_pct': round(volatility, 2)
        }
        
        return data_summary, None
    
    except Exception as e:
        return None, f"Error fetching data: {str(e)}"

def query_llm(question, stock_data, model="llama3.2"):
    """Query Ollama LLM with stock data context."""
    
    # Create a context prompt with the stock data
    context = f"""You are a financial analyst assistant. Answer questions about stock performance based on the following data:

Stock Data:
- Company: {stock_data['company_name']} ({stock_data['ticker']})
- Sector: {stock_data['sector']}
- Analysis Period: {stock_data['period_years']} year(s) from {stock_data['start_date']} to {stock_data['end_date']}
- Starting Price: ${stock_data['start_price']}
- Ending Price: ${stock_data['end_price']}
- Total Return: {stock_data['total_return_pct']}%
- Highest Price: ${stock_data['high_price']}
- Lowest Price: ${stock_data['low_price']}
- Average Daily Volume: {stock_data['avg_daily_volume']:,} shares
- Annualized Volatility: {stock_data['volatility_pct']}%

User Question: {question}

Please provide a clear, concise answer based on this data. If the question cannot be answered with the available data, explain what additional information would be needed."""

    try:
        response = ollama.chat(
            model=model,
            messages=[
                {
                    'role': 'user',
                    'content': context
                }
            ]
        )
        
        return response['message']['content']
    
    except Exception as e:
        return f"Error querying LLM: {str(e)}\n\nMake sure Ollama is running and the model '{model}' is installed."

def analyze_stock(ticker, years, question, model):
    """Main function to analyze stock and answer question."""
    
    # Validate inputs
    ticker = ticker.strip().upper()
    if not ticker:
        return "Please enter a valid stock ticker.", ""
    
    if years < 1 or years > 5:
        return "Please select a time period between 1 and 5 years.", ""
    
    if not question.strip():
        return "Please enter a question about the stock.", ""
    
    # Fetch stock data
    stock_data, error = get_stock_data(ticker, years)
    
    if error:
        return error, ""
    
    # Format stock data for display
    data_display = f"""**Stock Information:**
- **Company:** {stock_data['company_name']} ({stock_data['ticker']})
- **Sector:** {stock_data['sector']}
- **Period:** {stock_data['period_years']} year(s) ({stock_data['start_date']} to {stock_data['end_date']})

**Performance Metrics:**
- **Starting Price:** ${stock_data['start_price']}
- **Ending Price:** ${stock_data['end_price']}
- **Total Return:** {stock_data['total_return_pct']}%
- **Highest Price:** ${stock_data['high_price']}
- **Lowest Price:** ${stock_data['low_price']}
- **Average Daily Volume:** {stock_data['avg_daily_volume']:,} shares
- **Annualized Volatility:** {stock_data['volatility_pct']}%
"""
    
    # Query LLM
    llm_response = query_llm(question, stock_data, model)
    
    return data_display, llm_response

# Create Gradio interface
with gr.Blocks(title="S&P 500 Stock Analysis with LLM") as app:
    gr.Markdown("# 📈 S&P 500 Stock Analysis with LLM")
    gr.Markdown("Ask questions about S&P 500 stock performance over 1-5 years using local AI via Ollama.")
    
    with gr.Row():
        with gr.Column(scale=1):
            ticker_input = gr.Textbox(
                label="Stock Ticker",
                placeholder="e.g., AAPL, MSFT, GOOGL",
                value="AAPL"
            )
            years_input = gr.Slider(
                minimum=1,
                maximum=5,
                value=1,
                step=1,
                label="Analysis Period (Years)"
            )
            model_input = gr.Dropdown(
                choices=["llama3.2", "llama3.1", "llama2", "mistral", "phi3"],
                value="llama3.2",
                label="Ollama Model"
            )
            question_input = gr.Textbox(
                label="Your Question",
                placeholder="e.g., How did this stock perform? Was it volatile?",
                lines=3,
                value="How did this stock perform over the selected period?"
            )
            analyze_btn = gr.Button("🔍 Analyze Stock", variant="primary")
        
        with gr.Column(scale=1):
            stock_data_output = gr.Markdown(label="Stock Data")
            llm_response_output = gr.Markdown(label="LLM Analysis")
    
    gr.Markdown("""
    ### Instructions:
    1. Enter an S&P 500 stock ticker (e.g., AAPL, MSFT, GOOGL)
    2. Select the analysis period (1-5 years)
    3. Choose your Ollama model (make sure it's installed)
    4. Ask a question about the stock's performance
    5. Click "Analyze Stock" to get AI-powered insights
    
    **Note:** Make sure Ollama is running locally with your chosen model installed.
    To install a model: `ollama pull llama3.2`
    """)
    
    analyze_btn.click(
        fn=analyze_stock,
        inputs=[ticker_input, years_input, question_input, model_input],
        outputs=[stock_data_output, llm_response_output]
    )

if __name__ == "__main__":
    app.launch()