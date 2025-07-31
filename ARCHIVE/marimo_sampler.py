import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import plotly.express as px
    import plotly.graph_objects as go
    from datetime import datetime
    import random
    return datetime, go, mo, np, pd, plt, px, random


@app.cell
def __(mo):
    mo.md(
        r"""
        # 🎛️ Marimo Interactive UI Sampler
        
        This notebook demonstrates all the interactive UI widgets available in Marimo, with live feedback and actions.
        """
    )
    return


@app.cell
def __(mo):
    mo.md("## 🔘 Buttons - Click for Actions")
    return


@app.cell
def __(mo):
    # Basic button with counter
    action_button = mo.ui.button(
        value=0,
        on_click=lambda value: value + 1,
        label="🚀 Perform Action",
        tooltip="Click to trigger an action",
        kind="success"
    )
    
    # Run button for code execution
    run_button = mo.ui.run_button(
        label="▶️ Run Calculation"
    )
    
    mo.hstack([action_button, run_button], justify="start", gap=2)
    return action_button, run_button


@app.cell
def __(action_button, mo, random):
    # Button feedback - shows when button is clicked
    if action_button.value > 0:
        result = random.randint(1, 100)
        feedback = mo.md(f"✅ **Action executed!** Random number generated: **{result}** (Click count: {action_button.value})")
    else:
        feedback = mo.md("*Click the action button above to see feedback*")
    
    feedback
    return feedback,


@app.cell
def __(mo, np, run_button):
    # This cell runs when run_button is clicked
    if run_button.value is not None and run_button.value > 0:
        calculation_result = np.random.normal(50, 15, 1000)
        run_feedback = mo.md(f"🧮 **Calculation complete!** Generated {len(calculation_result)} random numbers with mean: **{calculation_result.mean():.2f}** (Runs: {run_button.value})")
    else:
        calculation_result = np.array([])
        run_feedback = mo.md("*Click the Run Calculation button to execute*")
    
    run_feedback
    return calculation_result, run_feedback


@app.cell
def __(mo):
    mo.md("## 📋 Dropdowns - Select and Trigger")
    return


@app.cell
def __(mo):
    # Dataset dropdown
    dataset_dropdown = mo.ui.dropdown(
        options=["iris", "tips", "stocks", "gapminder"],
        value="iris",
        label="Select Dataset"
    )
    
    # Chart type dropdown
    chart_dropdown = mo.ui.dropdown(
        options={
            "scatter": "🔵 Scatter Plot", 
            "bar": "📊 Bar Chart", 
            "line": "📈 Line Chart",
            "histogram": "📋 Histogram"
        },
        value="scatter",
        label="Chart Type"
    )
    
    mo.hstack([dataset_dropdown, chart_dropdown], justify="start", gap=2)
    return chart_dropdown, dataset_dropdown


@app.cell
def __(chart_dropdown, dataset_dropdown, mo, px):
    # Generate chart based on dropdown selections
    if dataset_dropdown.value and chart_dropdown.value:
        dataset_name = dataset_dropdown.value
        chart_type = chart_dropdown.value
        
        # Load dataset (sample first 100 rows to reduce size)
        if dataset_name == "iris":
            data = px.data.iris().head(100)
            x_col, y_col = "sepal_length", "sepal_width"
        elif dataset_name == "tips":
            data = px.data.tips().head(100)
            x_col, y_col = "total_bill", "tip"
        elif dataset_name == "stocks":
            data = px.data.stocks().head(100)
            x_col, y_col = "date", "GOOG"
        else:  # gapminder
            data = px.data.gapminder().head(100)
            x_col, y_col = "year", "lifeExp"
        
        # Create compact chart based on selection
        if chart_type == "scatter":
            fig = px.scatter(data.head(50), x=x_col, y=y_col, title=f"Scatter: {dataset_name.title()}", width=600, height=400)
        elif chart_type == "bar":
            fig = px.bar(data.head(15), x=x_col, y=y_col, title=f"Bar: {dataset_name.title()}", width=600, height=400)
        elif chart_type == "line":
            fig = px.line(data.head(30), x=x_col, y=y_col, title=f"Line: {dataset_name.title()}", width=600, height=400)
        else:  # histogram
            fig = px.histogram(data.head(50), x=x_col, title=f"Histogram: {dataset_name.title()}", width=600, height=400)
        
        # Optimize plotly output
        fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
        
        chart_output = mo.Html(fig.to_html(include_plotlyjs='cdn', div_id="chart"))
        dropdown_info = mo.md(f"📊 **Chart Updated:** {chart_type.title()} chart using **{dataset_name}** dataset")
        dropdown_fig = fig
        
        mo.vstack([dropdown_info, chart_output])
    else:
        mo.md("*Select dataset and chart type to generate visualization*")
    return chart_output, chart_type, data, dataset_name, dropdown_fig, dropdown_info, x_col, y_col


@app.cell
def __(mo):
    mo.md("## 🎚️ Sliders - Dynamic Value Updates")
    return


@app.cell
def __(mo):
    # Number slider
    value_slider = mo.ui.slider(
        start=0, 
        stop=100, 
        value=50,
        label="Adjust Value",
        show_value=True
    )
    
    # Range slider
    range_slider = mo.ui.range_slider(
        start=0,
        stop=1000,
        value=[200, 800],
        label="Select Range",
        show_value=True
    )
    
    mo.vstack([value_slider, range_slider])
    return range_slider, value_slider


@app.cell
def __(mo, np, plt, range_slider, value_slider):
    # Live updates based on slider values
    current_value = value_slider.value
    min_range, max_range = range_slider.value
    
    # Generate data based on slider values
    x = np.linspace(min_range, max_range, 100)
    y = np.sin(x / current_value) * current_value
    
    # Create compact matplotlib plot
    slider_fig, ax = plt.subplots(figsize=(8, 3), dpi=80)
    ax.plot(x, y, 'b-', linewidth=1.5)
    ax.set_title(f'Sin Wave: A={current_value}, Range=[{min_range}, {max_range}]', fontsize=10)
    ax.set_xlabel('X values', fontsize=9)
    ax.set_ylabel('Y values', fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.tick_params(labelsize=8)
    plt.tight_layout()
    
    slider_info = mo.md(f"📈 **Live Update:** Amplitude = **{current_value}**, Range = **[{min_range}, {max_range}]**")
    
    mo.vstack([slider_info, mo.as_html(slider_fig)])
    return ax, current_value, slider_fig, max_range, min_range, x, y


@app.cell
def __(mo):
    mo.md("## ✅ Checkboxes & Switches - Toggle Features")
    return


@app.cell
def __(mo):
    # Multiple checkboxes
    show_grid = mo.ui.checkbox(label="Show Grid", value=True)
    show_legend = mo.ui.checkbox(label="Show Legend", value=False)
    dark_theme = mo.ui.switch(label="Dark Theme")
    animate = mo.ui.switch(label="Enable Animation")
    
    mo.hstack([
        mo.vstack([show_grid, show_legend]), 
        mo.vstack([dark_theme, animate])
    ], justify="start", gap=4)
    return animate, dark_theme, show_grid, show_legend


@app.cell
def __(animate, dark_theme, mo, np, pd, px, show_grid, show_legend):
    # Chart that responds to checkbox/switch states (reduced data)
    data_points = np.random.randn(30, 2)  # Fewer points
    df_scatter = pd.DataFrame(data_points, columns=['X', 'Y'])
    df_scatter['Category'] = np.random.choice(['A', 'B', 'C'], 30)
    
    # Create compact plotly figure with conditional formatting
    fig_interactive = px.scatter(
        df_scatter, 
        x='X', 
        y='Y', 
        color='Category',
        title="Interactive Plot",
        width=600,
        height=350
    )
    
    # Optimize layout
    fig_interactive.update_layout(margin=dict(l=20, r=20, t=40, b=20))
    
    # Apply checkbox settings
    if not show_legend.value:
        fig_interactive.update_layout(showlegend=False)
    
    if not show_grid.value:
        fig_interactive.update_xaxes(showgrid=False)
        fig_interactive.update_yaxes(showgrid=False)
    
    if dark_theme.value:
        fig_interactive.update_layout(template="plotly_dark")
    
    if animate.value:
        fig_interactive.update_traces(
            marker=dict(size=12),
            selector=dict(mode='markers')
        )
    
    # Status display
    settings = []
    if show_grid.value: settings.append("Grid ON")
    if show_legend.value: settings.append("Legend ON") 
    if dark_theme.value: settings.append("Dark Theme")
    if animate.value: settings.append("Animation ON")
    
    status = mo.md(f"⚙️ **Current Settings:** {', '.join(settings) if settings else 'Default settings'}")
    
    mo.vstack([status, mo.Html(fig_interactive.to_html(include_plotlyjs='cdn', div_id="interactive"))])
    return df_scatter, fig_interactive, settings, status


@app.cell
def __(mo):
    mo.md("## 📝 Text Inputs - Process User Input")
    return


@app.cell
def __(mo):
    # Text inputs
    user_name = mo.ui.text(
        placeholder="Enter your name",
        label="Name"
    )
    
    message_area = mo.ui.text_area(
        placeholder="Type a message here...",
        label="Message",
        rows=3
    )
    
    number_input = mo.ui.number(
        value=42,
        label="Lucky Number"
    )
    
    mo.vstack([user_name, message_area, number_input])
    return message_area, number_input, user_name


@app.cell
def __(message_area, mo, number_input, user_name):
    # Process text inputs with live feedback
    name = user_name.value or "Anonymous"
    message = message_area.value or "No message"
    lucky_num = number_input.value
    
    # Generate response based on inputs
    word_count = len(message.split())
    char_count = len(message)
    is_lucky = lucky_num % 7 == 0
    
    response = f"""
    👋 **Hello, {name}!**
    
    📨 **Your message:** "{message}"
    📊 **Stats:** {word_count} words, {char_count} characters
    🍀 **Lucky number {lucky_num}** {'✨ is lucky! (divisible by 7)' if is_lucky else '❌ not so lucky'}
    """
    
    mo.md(response)
    return char_count, is_lucky, lucky_num, message, name, response, word_count


@app.cell
def __(mo):
    mo.md("## 🎭 Multi-Select & Radio - Choice Widgets")
    return


@app.cell
def __(mo):
    # Multi-select for multiple choices
    colors_multiselect = mo.ui.multiselect(
        options=["red", "blue", "green", "yellow", "purple", "orange"],
        label="Select Colors"
    )
    
    # Radio buttons for single choice
    size_radio = mo.ui.radio(
        options={"small": "Small (10)", "medium": "Medium (25)", "large": "Large (50)"},
        value="medium",
        label="Choose Size"
    )
    
    mo.vstack([colors_multiselect, size_radio])
    return colors_multiselect, size_radio


@app.cell
def __(colors_multiselect, mo, np, plt, size_radio):
    # Create visualization based on selections
    selected_colors = colors_multiselect.value or ["blue"]
    # Map radio value to size
    if size_radio.value == "small":
        size_value = 10
    elif size_radio.value == "medium":
        size_value = 25
    else:  # large
        size_value = 50
    
    # Generate compact scatter plot with selected colors
    n_points = len(selected_colors) * 15  # Reduced points
    multi_fig, ax_multi = plt.subplots(figsize=(7, 4), dpi=80)
    
    for i, color in enumerate(selected_colors):
        x_points = np.random.normal(i*2, 0.5, 15)  # Fewer points
        y_points = np.random.normal(0, 1, 15)
        ax_multi.scatter(x_points, y_points, c=color, s=size_value, alpha=0.7, label=color)
    
    ax_multi.set_title(f'Multi-Select (Size: {size_value})', fontsize=10)
    ax_multi.legend(fontsize=8)
    ax_multi.grid(True, alpha=0.3)
    ax_multi.tick_params(labelsize=8)
    plt.tight_layout()
    
    multi_summary = mo.md(f"🎨 **Selected:** {len(selected_colors)} colors | **Size:** {size_radio.value} ({size_value} pts)")
    
    mo.vstack([multi_summary, mo.as_html(multi_fig)])
    return ax_multi, multi_fig, n_points, selected_colors, size_value, multi_summary, x_points, y_points


@app.cell
def __(mo):
    mo.md("## 📋 Forms - Structured Input Collection")
    return


@app.cell
def __(mo):
    # Form with multiple inputs using batch pattern
    user_form = (
        mo.md(
            '''
            **User Information Form**
            
            Name: {name}
            
            Age: {age}
            
            Favorite Color: {favorite_color}
            
            {subscribe}
            
            Feedback: {feedback}
            '''
        )
        .batch(
            name=mo.ui.text(placeholder="Your name"),
            age=mo.ui.number(value=25, start=1, stop=120),
            favorite_color=mo.ui.dropdown(["red", "blue", "green", "yellow"]),
            subscribe=mo.ui.checkbox(label="Subscribe to newsletter"),
            feedback=mo.ui.text_area(placeholder="Your feedback", rows=3)
        )
        .form(show_clear_button=True, bordered=True)
    )
    
    user_form
    return user_form,


@app.cell
def __(mo, user_form):
    # Process form submission
    if user_form.value:
        form_data = user_form.value
        
        # Create a formatted response
        response_html = f"""
        <div style="background: #f0f8ff; padding: 20px; border-radius: 10px; border-left: 4px solid #4CAF50;">
            <h3>📋 Form Submission Received!</h3>
            <p><strong>Name:</strong> {form_data.get('name', 'Not provided')}</p>
            <p><strong>Age:</strong> {form_data.get('age', 'Not provided')}</p>
            <p><strong>Favorite Color:</strong> {form_data.get('favorite_color', 'Not selected')}</p>
            <p><strong>Newsletter:</strong> {'✅ Subscribed' if form_data.get('subscribe') else '❌ Not subscribed'}</p>
            <p><strong>Feedback:</strong> {form_data.get('feedback', 'No feedback provided')}</p>
        </div>
        """
        
        form_output = mo.Html(response_html)
    else:
        form_data = None
        response_html = ""
        form_output = mo.md("*Fill out and submit the form above to see processed data*")
    
    form_output
    return form_data, response_html


@app.cell
def __(mo):
    mo.md(
        r"""
        ## 🎯 Summary
        
        This sampler demonstrates Marimo's interactive capabilities:
        
        - **Buttons** trigger actions and provide immediate feedback
        - **Dropdowns** change chart types and datasets dynamically  
        - **Sliders** update visualizations in real-time
        - **Checkboxes/Switches** toggle chart features
        - **Text Inputs** process and respond to user input
        - **Multi-select/Radio** control visualization parameters
        - **Forms** collect structured data with validation
        
        All widgets are reactive and provide instant visual feedback! 🚀
        """
    )
    return


if __name__ == "__main__":
    app.run()