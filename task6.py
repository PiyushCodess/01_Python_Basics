from flask import Flask, render_template_string
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io, base64

app = Flask(__name__)

@app.route("/")
def dashboard():
    df = pd.DataFrame({"category":["A","A","B","B","C"], "value":[10,15,7,8,20]})
    fig, ax = plt.subplots()
    df.groupby("category").sum().plot(kind='bar', ax=ax, legend=False)
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    img = base64.b64encode(buf.read()).decode('ascii')
    html = f"<h1>Simple Dashboard</h1><img src='data:image/png;base64,{img}'/>"
    return html

if __name__ == "__main__":
    app.run(debug=True, port=5003)
