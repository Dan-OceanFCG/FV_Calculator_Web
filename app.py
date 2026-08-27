#!/usr/bin/env python3

from flask import Flask, render_template, request

app = Flask(__name__)

def CalculateFutureValue(monthlyInvestment, yearlyRate, months):
    futureValue = 0.0

    for i in range(months):
        futureValue = (
            futureValue + monthlyInvestment
        ) * (1 + ((yearlyRate / 100) / 12))

    return futureValue


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":
        monthlyInvestment = float(
            request.form["monthlyInvestment"]
        )
        yearlyRate = float(
            request.form["yearlyRate"]
        )
        months = int(
            request.form["months"]
        )

        result = CalculateFutureValue(
            monthlyInvestment,
            yearlyRate,
            months
        )

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)
