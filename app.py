from flask import Flask, render_template, request
import requests


app = Flask(__name__)

# TODO: replace with your Azure API server URL
api_url = "https://bpramjit-ml-api-bzfkftfwdvd3aqgn.westus3-01.azurewebsites.net/predict"


@app.route("/")
def home():
    """Render the salary prediction form."""
    return render_template("index.html", prediction=None, error=None)


@app.route("/predict", methods=["POST"])
def predict():
    """Collect form inputs and forward them to the Azure API for prediction."""
    try:
        payload = {
            "age": request.form["age"],
            "gender": request.form["gender"],
            "country": request.form["country"],
            "highest_deg": request.form["highest_deg"],
            "coding_exp": request.form["coding_exp"],
            "title": request.form["title"],
            "company_size": request.form["company_size"],
        }

        print(f"Sending payload to API: {payload}")

        response = requests.post(api_url, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        print(f"API response: {result}")

        if "predicted_salary" in result:
            return render_template(
                "index.html",
                prediction=float(result["predicted_salary"]),
                error=None,
            )

        return render_template(
            "index.html",
            prediction=None,
            error=result.get("error", "Unexpected response from API"),
        )

    except requests.exceptions.RequestException as e:
        return render_template("index.html", prediction=None, error=str(e))
    except Exception as e:
        return render_template("index.html", prediction=None, error=str(e))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
